---
title: "Trở lại không gian năng lượng"
source: content/N11-elliptic-equations/01-sobolev-spaces/08-esb-energy-space.md
source_hash: "e299fd75"
translator: agent
reviewed_by: ""
---

## Hai tên gọi của một không gian

N9 đã giải bài toán Dirichlet trong không gian năng lượng $V(U)$ của @def:psv-energy, và đã hứa một cách mô tả tốt hơn. Đây là cách mô tả đó.

::: proposition prop:esb-energy-space (Không gian năng lượng)
Với mọi tập mở $U$ ta có $V(U) = H_0^1(U)$, và gradient của N9 là gradient yếu.
:::

::: proof
Cho $u \in V(U)$ với các hàm thử $v_j \to u$ và $\partial_i v_j \to g_i$ trong $L^2(U)$. Theo bước thứ hai trong chứng minh của @thm:esb-complete, $g_i$ là đạo hàm yếu $\partial_i u$. Vậy $v_j \to u$ trong $H^1(U)$, và $u \in H_0^1(U)$. Ngược lại, hội tụ trong $H^1(U)$ là hội tụ của các hàm và của các đạo hàm cấp một của chúng trong $L^2(U)$.
:::

Từ nay ta viết $H_0^1(U)$. Mọi kết quả của N9 về $V(U)$ đều đúng cho nó. Nói riêng, với $U$ bị chặn, tích phân $\int_U |\nabla u|^2 \, dx$ là bình phương của một chuẩn tương đương với chuẩn của $H^1(U)$ (@prop:psv-poincare).

## Cắt và so sánh

::: proposition prop:esb-zero-rules (Các quy tắc cho giá trị biên bằng không)
Cho $1 \le p < \infty$.

1. Nếu $u_j \to u$ trong $W^{1,p}(U)$ thì $(u_j)_+ \to u_+$ trong $W^{1,p}(U)$.
2. Nếu $u \in W_0^{1,p}(U)$ thì $u_+$, $u_-$ và $|u|$ thuộc $W_0^{1,p}(U)$, và $(u - k)_+$ và $\min(u, k)$ với $k \ge 0$ cũng vậy.
3. Nếu $0 \le v \le u$ hầu khắp nơi, với $v \in W^{1,p}(U)$ và $u \in W_0^{1,p}(U)$, thì $v \in W_0^{1,p}(U)$.
:::

::: proof
*Phần 1.* Chỉ cần tìm được sự hội tụ như vậy cho một dãy con của mỗi dãy con. Vậy ta có thể giả sử $u_j \to u$ hầu khắp nơi. Vì $|s_+ - t_+| \le |s - t|$ nên các hàm hội tụ trong $L^p(U)$. Với các gradient, @lem:esb-truncation cho
$$ \nabla (u_j)_+ - \nabla u_+ = \mathbf{1}_{\{u_j > 0\}} (\nabla u_j - \nabla u) + \big( \mathbf{1}_{\{u_j > 0\}} - \mathbf{1}_{\{u > 0\}} \big) \nabla u . $$
Số hạng thứ nhất tiến tới $0$ trong $L^p(U)$. Số hạng thứ hai có độ lớn không vượt quá $|\nabla u|$. Nó tiến tới $0$ ở nơi $u \ne 0$, và bằng $0$ hầu khắp nơi trên $\{ u = 0 \}$, vì $\nabla u = 0$ ở đó. Định lý hội tụ bị trội hoàn tất chứng minh.

*Phần 2.* Cho $\varphi_j$ là các hàm thử với $\varphi_j \to u$. Khi đó $(\varphi_j)_+ \to u_+$ theo phần 1, và $(\varphi_j)_+ \in W_0^{1,p}(U)$ theo @prop:esb-local-approximation, vì nó bằng $0$ ngoài một tập compact. Vậy $u_+ \in W_0^{1,p}(U)$, và điều này cũng đúng với $u_- = (-u)_+$ và $|u| = u_+ + u_-$. Các hàm $(\varphi_j - k)_+$ cũng bằng $0$ ngoài giá của $\varphi_j$, và chúng hội tụ tới $(u - k)_+$. Các gradient hội tụ như trong phần 1, với $k$ thay cho $0$. Cuối cùng, $\min(u, k) = u - (u - k)_+$.

*Phần 3.* Với các hàm thử $\varphi_j \to u$, đặt $w_j = \min(v, (\varphi_j)_+) = v - (v - (\varphi_j)_+)_+$. Mỗi $w_j$ thuộc $W^{1,p}(U)$ và bằng $0$ ngoài một tập compact, nên $w_j \in W_0^{1,p}(U)$. Theo phần 1, $w_j \to v - (v - u)_+ = v$.
:::

Các quy tắc này cho phép ta so sánh hai hàm tại biên của một tập mở bất kỳ. Với $u, v \in W^{1,p}(U)$, ta nói $u \le v$ *trên $\partial U$* nếu $(u - v)_+ \in W_0^{1,p}(U)$. Với một miền Lipschitz, điều này có nghĩa là $Tu \le Tv$ hầu khắp nơi trên $\partial U$, theo @thm:esb-trace-kernel và @exr:esb-max. Chương 5 dùng định nghĩa này trong những miền không có toán tử vết.

## Các hàm liên tục triệt tiêu trên biên

@prop:psv-classical đã chứng tỏ cho các hàm lớp $C^2$ rằng giá trị $0$ tại biên đưa chúng vào không gian năng lượng. Bổ đề cắt cụt cho điều này với mọi hàm, và trong mọi tập mở bị chặn.

::: proposition prop:esb-zero-boundary (Giá trị không tại mỗi điểm biên)
Cho $U$ mở và bị chặn, và cho $1 \le p < \infty$. Nếu $u \in W^{1,p}(U)$ liên tục trên $\bar U$ và $u = 0$ trên $\partial U$ thì $u \in W_0^{1,p}(U)$.
:::

::: proof
Cho $\varepsilon > 0$. Tập $K = \{ x \in \bar U : u(x) \ge \varepsilon \}$ compact và không giao với $\partial U$. Hàm $(u - \varepsilon)_+$ bằng $0$ ngoài $K$, nên nó thuộc $W_0^{1,p}(U)$ theo @prop:esb-local-approximation. Cho $\varepsilon \to 0$. Khi đó $(u - \varepsilon)_+ \to u_+$ đều, và gradient $\mathbf{1}_{\{u > \varepsilon\}} \nabla u$ của nó hội tụ tới $\mathbf{1}_{\{u > 0\}} \nabla u = \nabla u_+$ trong $L^p(U)$ theo định lý hội tụ bị trội. Vậy $u_+ \in W_0^{1,p}(U)$. Cùng chứng minh đó cho $-u$ cho kết quả với $u_-$, và $u = u_+ - u_-$.
:::

::: example ex:esb-distance (Khoảng cách tới biên)
Cho $U$ là một tập mở bị chặn bất kỳ và $d(x)$ là khoảng cách từ $x$ tới $\partial U$. Khi đó $|d(x) - d(y)| \le |x - y|$, nên $|\nabla d| \le 1$ hầu khắp nơi, và $d = 0$ trên $\partial U$. Theo @prop:esb-zero-boundary, $d \in W_0^{1,p}(U)$ với mọi $p < \infty$, dù biên có gồ ghề đến đâu. Vậy $H_0^1(U)$ luôn có những hàm dương trên toàn $U$.
:::

::: pitfall pit:esb-point (Chiều ngược lại là sai)
Cho $U = B_1 \setminus \{0\}$ trong $\mathbb{R}^n$ với $n \ge 2$. Điểm $0$ thuộc $\partial U$. Cho $\varphi \in C_c^\infty(B_1)$ với $\varphi(0) = 1$. Khi đó $\varphi \in H_0^1(U)$, mặc dù $\varphi$ bằng $1$ tại một điểm biên (@exr:esb-point-capacity). Không gian $H_0^1$ không nhìn thấy một điểm đơn lẻ. Trong một miền Lipschitz, điều này không thể xảy ra: theo @thm:esb-trace-kernel, một hàm trong $H_0^1(U)$ liên tục trên $\bar U$ thì bằng $0$ tại mỗi điểm biên.
:::

::: check chk:esb-energy-space
1. Hàm $1 - |x|$ có thuộc $H_0^1(B_1)$ không? Còn $\sqrt{1 - |x|}$?
2. Cho $u \in H_0^1(U)$ với $u \ge 0$. Hãy chứng tỏ rằng có các $\varphi_j \ge 0$ trong $C_c^\infty(U)$ với $\varphi_j \to u$ trong $H^1(U)$.
3. Khi số chiều là $1$, cho $U = (-1, 1) \setminus \{0\}$. Hàm $1 - |x|$ có thuộc $H_0^1(U)$ không?
:::
