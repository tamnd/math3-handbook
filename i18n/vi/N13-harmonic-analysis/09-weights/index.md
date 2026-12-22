---
title: "Các bất đẳng thức có trọng và các trọng $A_p$"
source: content/N13-harmonic-analysis/09-weights/index.md
source_hash: "e2478942"
translator: agent
reviewed_by: ""
---

Trên $L^2(\mathbb{R})$ hàm cực đại thỏa mãn $\int (Mf)^2 \, dx \le C \int |f|^2 \, dx$. Với những mật độ $w \ge 0$ nào thì $\int (Mf)^2 \, w \, dx \le C \int |f|^2 \, w \, dx$ vẫn đúng?

Với $w = |x|^a$ trên đường thẳng, nó đúng khi và chỉ khi $-1 < a < 1$. Với số mũ $4$ thay cho $2$, nó đúng khi và chỉ khi $-1 < a < 3$ (@fig:hwt-opening).

::: figure fig:hwt-opening {fig=n13-hwt-opening width=0.8}
Các cặp $(p, a)$ mà với chúng hàm cực đại trên đường thẳng bị chặn trên $L^p$ với độ đo $|x|^a \, dx$. Các giới hạn $a = -1$ và $a = p - 1$ không thuộc tập này. Các điểm đánh dấu $a = \frac12$ và $a = 1$ với $p = 2$: điểm thứ nhất nằm trong tập, còn điểm thứ hai thì không.
:::

Muckenhoupt tìm ra một điều kiện quyết định điều này cho mọi hàm trọng. Với $p = 2$ nó nói rằng tích của trung bình của $w$ và trung bình của $\frac1w$ có cùng một cận cho mọi hình lập phương. Với $w = |x|^{1/2}$ tích lớn nhất là $\frac32$. Cũng từ điều kiện đó suy ra các cận cho mọi toán tử Calderón-Zygmund.

## Mục tiêu

Sau chương này bạn có thể:

- xác định xem các hàm trọng đơn giản có thỏa mãn điều kiện $A_p$ hay không, và tính đặc trưng của chúng;
- chứng minh các cận yếu và cận mạnh cho hàm cực đại với một hàm trọng;
- dùng tính chất Hölder ngược để thay đổi số mũ $p$;
- phân tích một hàm trọng thành thừa số bằng thuật toán Rubio de Francia;
- chặn các tích phân kỳ dị trên $L^p(w)$ bằng cách so sánh với hàm cực đại;
- mở rộng một cận với một số mũ sang mọi số mũ và sang các dãy hàm;
- nói chuẩn của một toán tử tăng thế nào theo đặc trưng.

## Kiến thức cần có

Bạn cần định lý cực đại nhị phân và các hình lập phương dừng của Chương 1 (@thm:hmx-dyadic, @eq:hmx-stopping), @thm:hmx-radon, @prop:hmx-kolmogorov, @thm:hip-marcinkiewicz và @lem:hip-converse. Mục 9.6 dùng các toán tử Calderón-Zygmund (@def:hcz-operator) và các tích phân bị cắt cực đại của chúng (@thm:hcz-cotlar). Mục 9.5 dùng BMO ở phần cuối.

Hàm $Mf$ là hàm cực đại trên các hình cầu có tâm $x$. Các hàm nhận giá trị phức trừ khi có nói rõ là thực. Một hình lập phương $Q$ có các cạnh song song với các trục và có độ dài cạnh $\ell(Q)$. Trung bình của $f$ trên $Q$ là $f_Q = \frac{1}{|Q|} \int_Q f \, dx$, và $rQ$ là hình lập phương có cùng tâm và có cạnh dài gấp $r$ lần. Biên của một hình lập phương là một tập có độ đo không, nên hình lập phương có thể mở hoặc đóng. Số $\omega_n$ là độ đo của hình cầu đơn vị, và $p' = \frac{p}{p - 1}$. Chữ $C$ chỉ một hằng số có thể thay đổi từ dòng này sang dòng khác.
