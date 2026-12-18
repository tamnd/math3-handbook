---
title: "Độ đo tích và định lý Fubini-Tonelli"
source: content/N6-measure/07-fubini-tonelli/index.md
source_hash: "f7026be6"
translator: agent
reviewed_by: ""
---

Làm sao tìm diện tích của một miền trong mặt phẳng? Cắt nó bằng các đường thẳng đứng, đo độ dài của mỗi lát cắt, rồi cộng các độ dài lại. @fig:fub-opening làm điều này cho một hình tròn có một lỗ lệch tâm. Độ dài $m(E_x)$ của lát cắt tại $x$ là một hàm của $x$, và diện tích của $E$ là tích phân của hàm này. Các lát cắt nằm ngang phải cho cùng diện tích đó. N2 đã chứng minh điều này cho tích phân Riemann trên một hộp (@thm:fubini-box). Chương này chứng minh nó cho hai độ đo σ-hữu hạn bất kỳ, và chỉ ra khi nào ta được đổi thứ tự của hai tích phân.

::: figure fig:fub-opening {fig=n6-fub-opening width=0.95}
Trái: tập $E$, hình tròn đơn vị bỏ đi hình tròn mở bán kính $0.7$ tâm $(0.25, 0)$. Lát cắt thẳng đứng của nó tại $x' = -0.7$ là một khoảng, và lát cắt tại $x = 0.4$ là hai khoảng, ở trên và ở dưới lỗ. Phải: độ dài $m(E_x)$ của lát cắt tại $x$, với $-1 \le x \le 1$. Diện tích dưới đồ thị này là diện tích của $E$, $\pi (1 - 0.49) = 0.51 \pi \approx 1.602$.
:::

Trước hết ta nói những tập nào của một tích $X \times Y$ đo được, và chỉ ra rằng các lát cắt của chúng đo được (@sec:fub-rectangles). Sau đó độ dài các lát cắt cho một độ đo trên $X \times Y$, độ đo tích (@sec:fub-product-measure). Định lý Tonelli đổi thứ tự của hai tích phân của một hàm $f \ge 0$ (@sec:fub-tonelli), và định lý Fubini làm điều tương tự cho một hàm $f$ khả tích (@sec:fub-fubini). Ba ví dụ chỉ ra rằng các điều kiện là cần thiết (@sec:fub-counterexamples). Các ứng dụng gồm công thức bánh nhiều tầng, tích chập và tích phân của $e^{-x^2}$ (@sec:fub-uses). Hai mục cuối cho P1 các dãy vô hạn biến ngẫu nhiên độc lập và luật mạnh số lớn (@sec:fub-link-p1, @sec:fub-strong-law).

## Mục tiêu

Sau chương này bạn có thể:

- tìm các lát cắt của một tập và của một hàm, và chỉ ra rằng chúng đo được;
- dựng tích của hai độ đo σ-hữu hạn, và nói vì sao nó duy nhất;
- đổi thứ tự lấy tích phân bằng định lý Tonelli cho $f \ge 0$ và bằng định lý Fubini cho $f$ khả tích;
- đưa ra các ví dụ mà hai tích phân lặp khác nhau, và nói điều kiện nào không thỏa;
- dùng công thức bánh nhiều tầng và tích chập;
- dựng các biến ngẫu nhiên độc lập từ các chữ số nhị phân của một số đều, và chứng minh luật mạnh số lớn.

## Kiến thức cần có

Từ Chương 2 bạn cần độ đo σ-hữu hạn, định lý π-λ và tính duy nhất của độ đo (@def:salg-measure, @thm:salg-pi-lambda, @prop:salg-sigma-finite-uniqueness). Từ Chương 3 bạn cần độ đo Lebesgue trên $\mathbb{R}^n$ và phân vị (@thm:omeas-translation-unique, @prop:omeas-quantile). Từ Chương 4 đến 6 bạn cần hàm đo được và các hàm bậc thang của chúng (@thm:mfn-simple-approx), tích phân (@def:lint-nonnegative, @def:lint-integral), định lý hội tụ đơn điệu (@thm:mct-monotone) và bổ đề thứ nhất của Borel và Cantelli (@prop:mct-borel-cantelli). Từ P1 bạn cần biến ngẫu nhiên độc lập và bất đẳng thức Chebyshev (@def:independent-random-variables, @thm:chebyshev-inequality).
