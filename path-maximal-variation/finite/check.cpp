// Standalone C++17 verifier. Its only input is the sequence of radius pairs.
// For each case we rebuild the signed coefficients from interval endpoints.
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
    const int last = argc == 2 ? atoi(argv[1]) : 18;
    require(argc<=2 && last>=3 && last<=18, "expected a maximum length in [3,18]");
    puts("n\tsigns\tresidual_cases\tcases_using_two_distinct_radii\tresult");
    for (int n=3; n<=last; ++n) {
        int64_t den = 1;
        for (int i=1; i<=n; ++i) den = lcm(den, int64_t(i));
        int64_t total = 0, mixed = 0;
        for (int mask=0; mask<(1<<(n-1)); ++mask) {
            // Add signed edge increments to the coefficients of their vertices.
            int c[18]{};
            for (int i=0; i<n-1; ++i) {
                int t = (mask & (1<<i)) ? 1 : -1;
                c[i] -= t;
                c[i+1] += t;
            }
            vector<int> peaks, valleys;
            vector<vector<int>> options;
            for (int i=0; i<n; ++i) {
                if (c[i]<0) valleys.push_back(i);
                if (c[i]>0) peaks.push_back(i);
            }
            require(!peaks.empty() && !valleys.empty(), "empty set of turns");
            if (peaks.size() <= 2) continue;
            for (int i : peaks) {
                vector<int> rs{0};
                // A nonzero ball must contain both flanking valleys
                // strictly in its interior and miss both endpoints.
                if (i != peaks.front() && i != peaks.back()) {
                    auto right = upper_bound(valleys.begin(),valleys.end(),i);
                    require(right!=valleys.begin() && right!=valleys.end(),"missing valleys");
                    for (int r=1; r<n; ++r)
                        if (0<i-r && i-r<*(right-1) && *right<i+r && i+r<n-1)
                            rs.push_back(r);
                }
                options.push_back(rs);
            }
            // Mixed-radix iteration, rightmost peak changes fastest.
            vector<int> index(peaks.size(),0);
            while (true) {
                bool analytic = true;
                for (size_t j=1; j+1<peaks.size(); ++j) {
                    int r = options[j][index[j]];
                    if (peaks[j]-r <= peaks[j-1] || peaks[j]+r >= peaks[j+1])
                        analytic = false;
                }
                if (!analytic) {
                    int64_t jumps[19]{};
                    auto add = [&](int i,int r,int w) {
                        require(r>=0 && r<=max(i,n-1-i), "invalid ball");
                        int a = max(0,i-r), b = min(n,i+r+1);
                        require(den%(b-a)==0, "nonintegral rescaling");
                        int64_t inc = w*(den/(b-a));
                        jumps[a] += inc;
                        jumps[b] -= inc;
                    };
                    for (size_t j=0; j<peaks.size(); ++j) {
                        int i = peaks[j];
                        add(i,options[j][index[j]],2*c[i]);
                    }
                    bool uses_two = false;
                    for (int i : valleys) {
                        int r = getchar();
                        int t = getchar();
                        require(r!=EOF && t!=EOF, "certificate ended early");
                        add(i,r,c[i]);
                        add(i,t,c[i]);
                        uses_two |= r!=t;
                    }
                    int64_t coeff=0, prefix=0;
                    for (int i=0; i<n; ++i) {
                        coeff += jumps[i];
                        prefix += coeff;
                        require((n-1)*abs(prefix)<=2*(n-2)*den,"prefix bound violated");
                    }
                    require(prefix==0 && coeff+jumps[n]==0,"incorrect total mass");
                    ++total;
                    mixed += uses_two;
                }
                int j = int(peaks.size())-1;
                while (j>=0 && ++index[j]==int(options[j].size())) index[j--]=0;
                if (j<0) break;
            }
        }
        printf("%d\t%d\t%lld\t%lld\tPASS\n",n,1<<(n-1),(long long)total,(long long)mixed);
        fflush(stdout);
    }
    require(getchar()==EOF && !ferror(stdin),"extra data or read error");
    return 0;
}
