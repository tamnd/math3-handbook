---
title: "Định lý Kahn-Kalai-Linial và định lý Friedgut"
source: content/D9-boolean-functions/07-influences-and-juntas/index.md
source_hash: "ee921a30"
translator: agent
reviewed_by: ""
---

Chương 2 đã chứng minh rằng mọi hàm Boole $f$ trên $n$ bit đều có một tọa độ với độ ảnh hưởng ít nhất là $\operatorname{Var}(f)/n$. Chương này chỉ ra rằng cận đúng lớn hơn cận đó một thừa số cỡ $\ln n$. Định lý Kahn-Kalai-Linial cho một tọa độ có độ ảnh hưởng ít nhất là $\operatorname{Var}(f) \ln n / (n \ln 81)$, và hàm bộ lạc cho thấy không thể cải thiện cỡ $\ln n / n$. Chứng minh áp dụng bất đẳng thức siêu co của Chương 6 cho các đạo hàm $D_i f$, vốn bằng $0$ trên phần lớn hình lập phương. Cùng phương pháp đó cho bất đẳng thức Talagrand và định lý Benjamini-Kalai-Schramm về độ nhạy với nhiễu. Nó cũng cho định lý Friedgut: một hàm có tổng độ ảnh hưởng nhỏ thì gần một hàm của ít bit, và số bit này không phụ thuộc vào $n$. @fig:kkln-influences so sánh độ ảnh hưởng lớn nhất của hai họ hàm với hai cận đó.

::: figure fig:kkln-influences {fig=d9-kkln-influences width=0.85}
Độ ảnh hưởng lớn nhất của $\mathrm{Tribes}_{w, s}$ với $s = s_w$ và $w = 3, \dots, 14$ (các chấm tô đặc) và của $\mathrm{Maj}_n$ với $n = 2^k + 1$, $k = 1, \dots, 17$ (các chấm rỗng), theo số bit $n$, trên các thang lôgarit. Đường nét đứt là $1/n$, cận Poincaré cho một hàm cân bằng, và đường nét liền là $\ln n / n$. Độ ảnh hưởng của các hàm bộ lạc luôn nằm giữa $0.74$ và $0.82$ lần $\ln n / n$. Độ ảnh hưởng của hàm đa số nằm giữa $1$ và $1.09$ lần $\sqrt{2/(\pi n)}$, lớn hơn nhiều khi $n$ lớn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng mọi hàm Boole $f$ trên $n$ bit đều có một tọa độ với độ ảnh hưởng ít nhất là $\operatorname{Var}(f) \ln n / (n \ln 81)$, và chứng minh cận chặt hơn $\operatorname{MaxInf}[f] \ge 9 \, I'^{-2} \, 9^{-I'}$ với $I' = \mathbf{I}[f]/\operatorname{Var}(f)$;
- chứng minh bất đẳng thức Talagrand cho các hàm thực trên hình lập phương, và suy ra từ nó định lý Kahn-Kalai-Linial với hằng số $\frac{1}{8}$;
- chứng minh rằng một dãy hàm Boole với $\sum_i \operatorname{Inf}_i[f_m]^2 \le n_m^{-a}$ là nhạy với nhiễu;
- tìm hàm tốt nhất của một tập bit $J$ cho trước, và chặn trên và chặn dưới khoảng cách từ nó tới $f$ bằng trọng lượng Fourier nằm ngoài $J$;
- chứng minh định lý Friedgut với cận $27^{\mathbf{I}[f]/\varepsilon}$ cho số bit, và dùng hàm bộ lạc để chỉ ra rằng số bit phải tăng theo hàm mũ của $\mathbf{I}[f]$.

## Kiến thức cần có

Bạn cần Chương 1: khai triển Fourier (@thm:wcub-expansion), đẳng thức Parseval (@thm:wcub-parseval), các [[fourier-weight|trọng lượng]] (@def:wcub-weight), trung bình theo các tọa độ (@prop:wcub-averaging) và khoảng cách giữa hai hàm (@prop:wcub-distance). Từ Chương 2, bạn cần [[influence-of-coordinate|độ ảnh hưởng]] và [[discrete-derivative-cube|đạo hàm]] (@def:infl-influence, @def:infl-derivative, @prop:infl-fourier, @prop:infl-monotone), bất đẳng thức Poincaré (@thm:infl-poincare) và [[tribes-function|hàm bộ lạc]] (@def:infl-tribes, @prop:infl-tribes). Từ Chương 3, bạn cần độ nhạy (@def:dsen-sensitivity, @eq:dsen-mean-sensitivity, @thm:dsen-sensitivity, @thm:dsen-nisan-szegedy). Bạn cần các dãy nhạy với nhiễu của Chương 4 (@def:nstb-sensitive, @prop:nstb-sensitive), cùng khoảng cách và sự tập trung phổ của Chương 5 (@def:tlrn-distance, @prop:tlrn-influence). Từ Chương 6, bạn cần [[hypercontractive-inequality|bất đẳng thức siêu co]] dưới hai dạng, @thm:hypc-two-four và @thm:hypc-main; chương này không chứng minh lại chúng. Về giải tích, bạn cần bất đẳng thức Hölder (@thm:lsp-holder). Về xác suất, bạn cần bất đẳng thức Jensen (@thm:jensen) và bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz-expectation), và từ D1, các bất đẳng thức Bonferroni (@thm:bonferroni). @prop:lsp-inclusions, @thm:hoeffding, @def:gnp-monotone và @thm:tlrn-low-degree, mỗi mục chỉ được dùng ở một chỗ.
