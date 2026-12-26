// Verify anchored prefix bounds for the centered maximal operator on Z.
// Two independent endpoints specify the values of the two constant tails.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
using namespace std;

static void require(bool ok, const char *why) {
    if (!ok) {
        fprintf(stderr, "FAIL: %s\n", why);
        exit(1);
    }
}

int main(int argc, char **argv) {
    const int last = argc == 2 ? atoi(argv[1]) : 14;
    require(argc<=2 && last>=3 && last<=14, "expected a window of length 3 to 14");
    puts("n\tsigns\tresidual_cases\tmixed_cases\tunequal_weights\tresult");
    for (int n=3; n<=last; ++n) {
        int64_t den = 2;
        for (int i=1; i<=2*n-3; i+=2) den = lcm(den,int64_t(i));
        int64_t total = 0, mixed = 0, unequal = 0;
        for (int mask=0; mask < (1<<(n-1)); ++mask) {
            // Edge signs plus the two endpoint terms in the augmented variation.
            int c[14]{};
            ++c[0];
            ++c[n-1];
            for (int i=0; i<n-1; ++i) {
                int s = (mask & (1<<i)) ? 1 : -1;
                c[i] -= s;
                c[i+1] += s;
            }
            vector<int> peaks, valleys;
            for (int i=0; i<n; ++i) {
                require(c[i]==0 || abs(c[i])==2,"bad turn");
                if (c[i]>0) peaks.push_back(i);
                if (c[i]<0) valleys.push_back(i);
            }
            require(peaks.size()==valleys.size()+1,"turns do not alternate");
            if (peaks.size()<=3) continue;
            vector<vector<int>> options;
            for (int p : peaks) {
                vector<int> allowed{0};
                if (p != peaks.front() && p != peaks.back()) {
                    auto v = upper_bound(valleys.begin(),valleys.end(),p);
                    require(v!=valleys.end() && v!=valleys.begin(),"missing valley");
                    // The two inequalities on r allow intervals beyond the window.
                    for (int r=1; r<n; ++r)
                        if (p-r<*(v-1) && p+r>*v && (p-r>0 || p+r<n-1))
                            allowed.push_back(r);
                }
                options.push_back(allowed);
            }
            vector<int> index(peaks.size(),0);
            while (true) {
                bool residual = false;
                for (size_t j=1; j+1<peaks.size(); ++j) {
                    int r = options[j][index[j]];
                    if (peaks[j]-r <= peaks[j-1] || peaks[j]+r >= peaks[j+1])
                        residual = true;
                }
                if (residual) {
                    // Rebuild point masses directly, without the search's prefix formula.
                    int64_t weight[14]{};
                    auto add = [&](int center, int r, int num) {
                        if (r==255) {
                            weight[0] += num*(den/2);
                            weight[n-1] += num*(den/2);
                            return;
                        }
                        require(0<=r && r<max(center,n-1-center),"bad radius");
                        require(den%(2*r+1)==0,"bad denominator");
                        const int64_t atom = num*(den/(2*r+1));
                        for (int i=center-r; i<=center+r; ++i)
                            weight[clamp(i,0,n-1)] += atom;
                    };
                    for (size_t j=0; j<peaks.size(); ++j)
                        add(peaks[j], options[j][index[j]], 60);
                    bool two = false, biased = false;
                    for (int v : valleys) {
                        int r = getchar(), t = getchar(), u = getchar();
                        require(r!=EOF && t!=EOF && u!=EOF, "incomplete certificate");
                        require(0<=u && u<=60,"bad numerator");
                        add(v,r,-u);
                        add(v,t,u-60);
                        two |= (r!=t);
                        biased |= (r!=t && u!=30);
                    }
                    int64_t prefix = 0;
                    for (int i=0; i<n; ++i) {
                        prefix += weight[i];
                        require(0<=prefix && prefix<=60*den,"prefix outside the unit interval");
                    }
                    require(prefix==60*den,"total mass differs from one");
                    ++total;
                    mixed += two;
                    unequal += biased;
                }
                int j = int(peaks.size())-1;
                while (j>=0 && ++index[j]==int(options[j].size())) index[j--]=0;
                if (j<0) break;
            }
        }
        printf("%d\t%d\t%lld\t%lld\t%lld\tPASS\n",n,1<<(n-1),
               (long long)total,(long long)mixed,(long long)unequal);
        fflush(stdout);
    }
    require(getchar()==EOF && !ferror(stdin),"extra data or read error");
    return 0;
}
