---
title: "Không gian Hardy và phân tích nguyên tử"
source: content/N13-harmonic-analysis/08-hardy-spaces/index.md
source_hash: "286b3a9c"
translator: agent
reviewed_by: ""
---

Biến đổi Hilbert không ánh xạ $L^1(\mathbb{R})$ vào $L^1(\mathbb{R})$. Với những hàm khả tích $f$ nào thì $Hf$ khả tích?

Khối $1_{[0, 1]}$ không phải là một hàm như vậy, vì biến đổi của nó chỉ giảm như $\frac{1}{\pi x}$. Hiệu $1_{[0, 1]} - 1_{[3, 4]}$ thì là một hàm như vậy. Hai đuôi khử nhau, và biến đổi giảm như $\frac{1}{x^2}$ (@fig:hhs-opening).

::: figure fig:hhs-opening {fig=n13-hhs-opening width=0.95}
Trái: biến đổi của $f = 1_{[0, 1]}$ và của $f_3 = 1_{[0, 1]} - 1_{[3, 4]}$. Phải: giá trị tuyệt đối của chúng với $x > 10$ trên các thang lôgarit, cùng các đường thẳng $\frac{1}{\pi x}$ và $\frac{3}{\pi x^2}$. Tích phân của $f$ là $1$, còn tích phân của $f_3$ là $0$.
:::

Tích phân bằng $0$ là điều kiện cần, nhưng chưa đủ. Không gian đúng là không gian Hardy $H^1$. Nó gồm các tổng của những mảnh đơn giản: mỗi mảnh sống trên một hình lập phương, có tích phân $0$, và không lớn hơn mức mà hình lập phương của nó cho phép.

## Mục tiêu

Sau chương này bạn có thể:

- nhận ra các nguyên tử, và viết các hàm đơn giản thành tổng của các nguyên tử;
- chứng minh rằng một toán tử Calderón-Zygmund ánh xạ $H^1$ vào $L^1$;
- cắt một hàm khả tích thành các nguyên tử nhờ hàm cực đại lớn của nó;
- chứng minh rằng trên đường thẳng $f \in H^1$ khi và chỉ khi $f$ và $Hf$ khả tích;
- mô tả các phiếm hàm tuyến tính bị chặn trên $H^1$ bằng các hàm của BMO;
- chứng minh rằng một tích $E \cdot B$ thuộc $H^1$ nếu $\operatorname{div} E = 0$ và $\operatorname{curl} B = 0$;
- nội suy giữa $H^1$ và $L^2$;
- tính $\lVert Hf \rVert_1$ cho một hàm bậc thang, và các nguyên tử nhị phân cho một bảng.

## Kiến thức cần có

Bạn cần các toán tử Calderón-Zygmund trên $L^1$ (@lem:hcz-extension, @thm:hcz-weak), các cận của các hàm cực đại (@prop:ldiff-maximal-lp, @thm:hmx-dyadic, @thm:hmx-majorant) và nhân Poisson (@prop:hmx-poisson). Mục 8.6 dùng BMO (@def:hbm-bmo), và Mục 8.7 dùng bất đẳng thức Hardy-Littlewood-Sobolev (@thm:hip-hls).

Các hàm nhận giá trị phức trừ khi có nói rõ là thực. Như trong Chương 7, $\ell(Q)$ là cạnh của một hình lập phương $Q$, và $f_Q$ là trung bình của $f$ trên $Q$. Hình lập phương $rQ$ có cùng tâm và có cạnh dài gấp $r$ lần, và $Q^* = 2 \sqrt n \, Q$. Ta viết $g_t(x) = t^{-n} g(x / t)$. Hằng số $C$ có thể thay đổi từ dòng này sang dòng khác.
