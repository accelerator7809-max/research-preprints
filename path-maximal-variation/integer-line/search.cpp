// C++17. Produce one binary certificate per case, in the order in the paper.
// The checker independently enumerates the cases and checks each certificate.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
using namespace std;

namespace {
constexpr int max_n = 14;
using Prefix = array<int64_t, max_n>;
struct Choice {
    Prefix mass{};
    unsigned char first = 0, second = 0, num = 30;
};
struct Turn { int vertex, weight; };

struct Search {
    int n;
    int64_t scale;
    int half_count[max_n]{};
    vector<Choice> balls[max_n], pairs[max_n];
    vector<Turn> peaks, valleys;
    Prefix low[max_n+1], high[max_n+1];
    unsigned char witness[3*max_n]{};
    int radius[max_n]{};

    explicit Search(int length) : n(length) {
        scale = 2;
        for (int d = 1; d <= 2*n-3; d+=2) scale = lcm(scale, int64_t(d));
        scale *= 60;
        for (int i = 0; i < n; ++i) {
            // The centered interval is averaged on the whole line.
            // Points outside the window carry the nearest endpoint value.
            for (int r = 0; r < max(i, n-1-i); ++r) {
                int len = 2*r+1;
                Choice x;
                x.first = x.second = static_cast<unsigned char>(r);
                for (int j = 0; j < n-1; ++j)
                    x.mass[j] = clamp(j-i+r+1, 0, len)*(scale/len);
                balls[i].push_back(x);
            }
            Choice limit;
            limit.first = limit.second = 255;
            limit.mass.fill(scale/2);
            balls[i].push_back(limit);
            pairs[i] = balls[i];
            // Try radius one first when looking for a valley lower bound.
            swap(pairs[i][0], pairs[i][1]);
            for (int r = 1; r < int(balls[i].size()); ++r)
                for (int t = 0; t < r; ++t) {
                    Choice x;
                    x.first = balls[i][r].first;
                    x.second = balls[i][t].first;
                    for (int j = 0; j < n-1; ++j)
                        x.mass[j] = (balls[i][r].mass[j]+balls[i][t].mass[j])/2;
                    pairs[i].push_back(x);
                }
            half_count[i] = int(pairs[i].size());
            for (int numerator : {20,40,15,45,12,48,24,36,10,50})
                for (int r = 1; r < int(balls[i].size()); ++r)
                    for (int t = 0; t < r; ++t) {
                        Choice x;
                        x.first = balls[i][r].first;
                        x.second = balls[i][t].first;
                        x.num = static_cast<unsigned char>(numerator);
                        for (int j = 0; j < n-1; ++j)
                            x.mass[j] = (balls[i][r].mass[j]/60)*numerator
                                      + (balls[i][t].mass[j]/60)*(60-numerator);
                        pairs[i].push_back(x);
                    }
        }
    }

    // Search first with a single radius per valley, then allow two radii.
    // low/high bound all possible contributions from the remaining valleys.
    bool cover(int index, const Prefix &residual, int mode) {
        for (int k = 0; k < n-1; ++k)
            if (residual[k] < low[index][k] || residual[k] > high[index][k])
                return false;
        if (index == int(valleys.size())) return true;
        const auto [v,w] = valleys[index];
        const int count = mode==0 ? int(balls[v].size()) : (mode==1 ? half_count[v] : int(pairs[v].size()));
        for (int t = 0; t < count; ++t) {
            const Choice &x = pairs[v][t];
            Prefix next{};
            for (int k = 0; k < n-1; ++k) next[k] = residual[k]-w*x.mass[k];
            if (cover(index+1, next, mode)) {
                witness[3*index] = x.first;
                witness[3*index+1] = x.second;
                witness[3*index+2] = x.num;
                return true;
            }
        }
        return false;
    }

    void assign_peaks(int index, const Prefix &mass) {
        if (index == int(peaks.size())) {
            // The analytic estimate already covers all other cases.
            bool long_ball = false;
            for (int j=1; j+1<int(peaks.size()); ++j) {
                int v = peaks[j].vertex;
                if (radius[v] >= min(v-peaks[j-1].vertex, peaks[j+1].vertex-v))
                    long_ball = true;
            }
            if (!long_ball) return;
            if (!cover(0,mass,0) && !cover(0,mass,1) && !cover(0,mass,2)) {
                fprintf(stderr,"No witness found for a case at n=%d.\n",n);
                for (auto [p,w] : peaks) fprintf(stderr,"(%d,%d) ",p,radius[p]);
                for (auto [p,w] : valleys) fprintf(stderr,"v%d ",p);
                fprintf(stderr,"\n");
                exit(1);
            }
            if (fwrite(witness,3,valleys.size(),stdout) != valleys.size()) exit(2);
            return;
        }
        const auto [i,w] = peaks[index];
        int stop = 1, cutoff = 0;
        if (index > 0 && index+1 < int(peaks.size())) {
            stop = max(i,n-1-i);
            int prev = -1, next = n;
            for (auto valley : valleys) {
                if (valley.vertex < i) prev = valley.vertex;
                else { next = valley.vertex; break; }
            }
            cutoff = max(i-prev, next-i);
        }
        for (int r = 0; r < stop; ++r) {
            if (r && r <= cutoff) continue;
            radius[i] = r;
            Prefix next{};
            for (int k = 0; k < n-1; ++k) next[k] = mass[k]+w*balls[i][r].mass[k];
            assign_peaks(index+1,next);
        }
    }

    void run() {
        for (int mask = 0; mask < (1 << (n-1)); ++mask) {
            peaks.clear();
            valleys.clear();
            int last = 1;
            for (int i = 0; i < n; ++i) {
                int s = i == n-1 ? -1 : ((mask >> i & 1) ? 1 : -1);
                int c = (last - s)/2;
                if (c > 0) peaks.push_back({i, c});
                if (c < 0) valleys.push_back({i,-c});
                last = s;
            }
            if (peaks.size() < 4) continue;
            low[valleys.size()].fill(0);
            high[valleys.size()].fill(scale);
            for (int j = int(valleys.size())-1; j >= 0; --j) {
                const auto [v,w] = valleys[j];
                for (int k = 0; k < n-1; ++k) {
                    int64_t a = scale, b = 0;
                    for (const auto &x : balls[v]) {
                        a = min(a,x.mass[k]);
                        b = max(b,x.mass[k]);
                    }
                    low[j][k] = low[j+1][k]+w*a;
                    high[j][k] = high[j+1][k]+w*b;
                }
            }
            assign_peaks(0,Prefix{});
        }
    }
};
} // namespace

int main(int argc, char **argv) {
    const int last = argc == 2 ? atoi(argv[1]) : max_n;
    if (argc>2 || last<3 || last>max_n) return 2;
    for (int n = 3; n <= last; ++n) Search(n).run();
    return fflush(stdout) == 0 ? 0 : 2;
}
