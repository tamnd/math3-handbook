---
title: "Xấp xỉ đa thức tốt nhất và định lý luân phiên Chebyshev"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/index.md
source_hash: "e6cfa9c3"
translator: agent
reviewed_by: ""
---

Giả sử một chương trình phải tính $e^x$ với $-1 \le x \le 1$ mà chỉ dùng hai phép nhân. Một đa thức bậc 2 không cần nhiều hơn thế, chẳng hạn $1 + x + \frac{x^2}{2}$, phần đầu của chuỗi Taylor. Sai số của đa thức này tại $x = 1$ là $0.218$. Đa thức $0.989040 + 1.130184 \, x + 0.554041 \, x^2$ tốn cùng một khối lượng tính toán, và sai số của nó không vượt quá $0.0451$ trên cả đoạn. Không có đa thức bậc 2 nào tốt hơn. @fig:chba-exponential cho thấy cả hai sai số.

::: figure fig:chba-exponential {fig=n23-chba-exponential width=0.8}
Sai số $e^x - p(x)$ trên $[-1, 1]$ của hai đa thức $p$ bậc 2. Đường nét đứt ứng với $1 + x + \frac{x^2}{2}$ và kết thúc ở $0.2183$. Đường nét liền ứng với đa thức tốt nhất. Đường này nhận các giá trị $\pm 0.04502$ với dấu xen kẽ tại bốn điểm được đánh dấu $-1$, $-0.4370$, $0.5601$ và $1$.
:::

Sai số của đa thức tốt nhất chạm vào hai mức nằm ngang bốn lần, với dấu xen kẽ. Chebyshev tìm ra dạng này cho các đa thức, và N3 có một chứng minh. Chương này hỏi dạng ấy còn đúng đến đâu. Những không gian hàm nào có đúng một xấp xỉ tốt nhất cho mỗi hàm liên tục? Câu trả lời là một điều kiện về số không điểm, và với những không gian như vậy các dấu xen kẽ lại xuất hiện.

Dạng này không chỉ mô tả xấp xỉ tốt nhất. Nó cho một cận dưới của sai số của mọi xấp xỉ khác, và nó cho một phương pháp hội tụ như một cấp số nhân. Nó giải thích vì sao một đa thức nhỏ trên $[-1, 1]$ không thể tăng nhanh hơn một đa thức Chebyshev ở bên ngoài đoạn này. Ở cuối chương ta thay các đa thức bằng thương của hai đa thức. Khi đó đối với $|x|$, sai số giảm từ cỡ $\frac1n$ xuống dưới $3 e^{-\sqrt n}$.

## Mục tiêu

Sau chương này bạn có thể:

- xác định xem một không gian hàm có phải là không gian Haar không, và nói được điều đó có ý nghĩa gì đối với xấp xỉ tốt nhất;
- dùng một vài điểm và dấu để chỉ ra rằng một xấp xỉ là tốt nhất, hoặc để biết nó còn cách xấp xỉ tốt nhất bao xa;
- dùng tính duy nhất mạnh để nói xấp xỉ tốt nhất thay đổi nhiều đến đâu khi hàm thay đổi;
- tính một xấp xỉ tốt nhất bằng phương pháp thay điểm, và giải thích vì sao phương pháp này hội tụ;
- chặn một đa thức và các đạo hàm của nó ở bên ngoài $[-1, 1]$ theo độ lớn của nó trên $[-1, 1]$;
- tìm xấp xỉ trung bình tốt nhất bằng phép nội suy tại các không điểm của một đa thức Chebyshev;
- nói được kiểu của một hàm hữu tỉ là gì, và chứng minh cận của Newman cho $|x|$.

## Kiến thức cần có

Từ N3 bạn cần xấp xỉ đều tốt nhất bằng đa thức (@def:sw-best-approximation) và các đa thức $T_n$ với $T_n(\cos \theta) = \cos n\theta$ (@def:sw-chebyshev-polynomial). [[equioscillation|Định lý dao động đều]] (@thm:sw-equioscillation) là một trường hợp riêng của những gì sẽ trình bày, và các chứng minh ở đây không dùng định lý này. Bạn cũng cần các tập compact: định lý về giá trị lớn nhất và nhỏ nhất (@thm:mcont-extreme-value), định lý Heine-Borel (@thm:cpt-heine-borel) và các tính chất của không gian định chuẩn hữu hạn chiều (@cor:nsp-finite-dim). Từ N1 bạn cần định lý giá trị trung gian (@thm:intermediate-value) và định lý Rolle (@thm:rolle). Từ A2 bạn cần công thức nội suy Lagrange (@prop:dual-lagrange). Mục về xấp xỉ trung bình dùng định lý hội tụ bị trội từ N6 (@thm:mct-dominated).

Từ cuốn này bạn chỉ cần tên của các đa thức $U_n$ trong @def:opol-classical, với $U_{n-1}(\cos \theta) = \frac{\sin n\theta}{\sin \theta}$. Không chứng minh nào trong phần bài học dùng đến các Chương 1 đến 11.

Mọi hàm trong chương này đều có giá trị thực, trừ khi ta nói khác. Ta ký hiệu $K$ là một không gian mêtric compact có ít nhất một điểm, và $C(K)$ là không gian các hàm liên tục $f \colon K \to \mathbb{R}$ với chuẩn $\lVert f \rVert = \max_K |f|$. Khoảng cách từ $f$ đến một tập $V \subseteq C(K)$ là $\operatorname{dist}(f, V) = \inf_{v \in V} \lVert f - v \rVert$. Như trong A1, $\mathcal{P}_n$ là không gian các đa thức thực bậc nhiều nhất là $n$. Số chiều của không gian này là $n + 1$. Ta viết $E_n(f)$ cho khoảng cách từ $f \in C[-1, 1]$ đến $\mathcal{P}_n$. Số $\operatorname{sgn} t$ là $1$, $0$ hoặc $-1$ tương ứng với $t > 0$, $t = 0$ hoặc $t < 0$. *Sai số* của một xấp xỉ $v$ của $f$ là hàm $f - v$: hàm trừ xấp xỉ.
