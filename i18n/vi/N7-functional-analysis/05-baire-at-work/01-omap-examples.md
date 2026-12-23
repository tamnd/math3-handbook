---
title: Bị chặn tại mỗi điểm
source: content/N7-functional-analysis/05-baire-at-work/01-omap-examples.md
source_hash: "3801aaf2"
translator: agent
reviewed_by: ""
---

Các tỉ sai phân của phần mở đầu là các phiếm hàm bị chặn trên các đa thức, và chúng bị chặn tại mỗi đa thức. Các chuẩn của chúng không bị chặn. Nguyên lý bị chặn đều của N3 chỉ ra rằng điều này chỉ có thể xảy ra trên một không gian không đầy đủ.

::: proposition prop:omap-polynomials (Tỉ sai phân trên các đa thức)
Cho $\mathcal{P}$ là không gian các đa thức thực với chuẩn $\lVert p \rVert_\infty = \max_{[0, 1]} |p|$, và cho $T_k p = k \big( p(1/k) - p(0) \big)$ với $k \ge 1$.

1. Mỗi $T_k$ là một phiếm hàm bị chặn trên $\mathcal{P}$, với $k \le \lVert T_k \rVert \le 2k$.
2. Với mỗi $p \in \mathcal{P}$, $T_k p \to p'(0)$. Vậy $\sup_k |T_k p| < \infty$.
3. Không gian $\mathcal{P}$ không đầy đủ.
:::

::: proof
1. $|T_k p| \le k \big( |p(1/k)| + |p(0)| \big) \le 2k \lVert p \rVert_\infty$. Với cận dưới, cho $p_N(x) = (1 - x)^N$. Khi đó $\lVert p_N \rVert_\infty = 1$ và $|T_k p_N| = k \big( 1 - (1 - 1/k)^N \big)$, và số này dần tới $k$ khi $N \to \infty$.
2. Theo định lý giá trị trung bình, $T_k p = p'(\xi_k)$ với một $\xi_k$ nào đó nằm giữa $0$ và $1/k$, và $p'$ liên tục tại $0$.
3. Nếu $\mathcal{P}$ đầy đủ, thì phần 2 và @thm:baire-uniform-boundedness sẽ cho $\sup_k \lVert T_k \rVert < \infty$. Điều này sai theo phần 1.
:::

::: lean prop:omap-polynomials
:::

Cùng công thức đó xác định các phiếm hàm bị chặn $T_k$ trên $C[0, 1]$, với cùng các cận cho chuẩn, và $C[0, 1]$ đầy đủ. Vậy họ này không thể bị chặn tại mỗi điểm của $C[0, 1]$. Theo phần 2 của @thm:baire-uniform-boundedness, các hàm $f$ với $\sup_k |T_k f| = \infty$ tạo thành một tập phần dư, và nói riêng là một tập trù mật. Hàm $\sqrt{x}$ là một trong các hàm đó, vì $T_k \sqrt{x} = k \cdot k^{-1/2} = \sqrt{k}$. Mỗi hàm liên tục là giới hạn đều của các hàm có hệ số góc cát tuyến tại $0$ không bị chặn.

Định lý Baire cũng trực tiếp chỉ ra rằng $\mathcal{P}$ không đầy đủ. Cho $\mathcal{P}_n$ là tập các đa thức bậc không quá $n$. Mỗi $\mathcal{P}_n$ hữu hạn chiều, nên nó đầy đủ, và do đó nó đóng trong $\mathcal{P}$. Không $\mathcal{P}_n$ nào chứa một hình cầu của $\mathcal{P}$. Thật vậy, nếu $\mathcal{P}_n$ chứa hình cầu tâm $p$ bán kính $r$, thì nó chứa $p + \frac{r}{2} x^{n+1}$, vì $\lVert x^{n+1} \rVert_\infty = 1$. Khi đó nó chứa $x^{n+1}$, điều này sai. Vậy $\mathcal{P} = \bigcup_n \mathcal{P}_n$ là một hợp đếm được của các tập đóng có phần trong rỗng. Theo phần 3 của @cor:baire-category, một không gian đầy đủ không bao giờ là một hợp như vậy.

## Nguyên lý và chứng minh của nó

N3 đã chứng minh nguyên lý này cho một họ các toán tử bị chặn $T_i \colon X \to Y$, trong đó $X$ là một không gian Banach và $Y$ là một không gian định chuẩn (@thm:baire-uniform-boundedness). Nếu $\sup_i \lVert T_i x \rVert < \infty$ với mỗi $x$, thì $\sup_i \lVert T_i \rVert < \infty$. Chứng minh có hai bước. Thứ nhất, các tập đóng $A_n = \{ x : \lVert T_i x \rVert \le n \text{ với mọi } i \}$ phủ $X$, nên theo định lý Baire một trong các tập đó chứa một hình cầu. Thứ hai, tính tuyến tính dời hình cầu này về gốc tọa độ, và một cận trên một hình cầu là một cận cho các chuẩn. Cụ thể, cho $A_n$ chứa hình cầu tâm $x_0$ bán kính $r$. Với $\lVert x \rVert < r$ và mỗi $i$,
$$ \lVert T_i x \rVert \le \lVert T_i (x_0 + x) \rVert + \lVert T_i x_0 \rVert \le 2 n , $$
nên $\lVert T_i \rVert \le 2 n / r$ với mỗi $i$. Với họ $T_k$ trên $\mathcal{P}$, phần 1 của @prop:omap-polynomials chỉ ra rằng không tập $A_n$ nào chứa một hình cầu. @cor:baire-pointwise-limit bổ sung rằng giới hạn tại mỗi điểm của các toán tử bị chặn trên một không gian Banach là một toán tử bị chặn. Không gian $c_{00}$ của @ex:baire-c00 và không gian $\mathcal{P}$ ở trên cho thấy tính đầy đủ là cần thiết.

Mọi định lý của chương này đều có cùng một dạng. Một không gian đầy đủ là một hợp đếm được của các tập đóng, định lý Baire cho một hình cầu nằm trong một trong các tập đó, và tính tuyến tính trải hình cầu này ra toàn không gian. Mục 5.2 áp dụng nguyên lý cho các dãy toán tử, với các công thức cầu phương và chuỗi Fourier làm ví dụ. Mục 5.3 và 5.4 chứng minh định lý ánh xạ mở và định lý toán tử ngược bị chặn, và Mục 5.5 chứng minh định lý đồ thị đóng. Mục 5.6 dùng định lý này cho các không gian con có bù, và Mục 5.7 quay lại định lý hàm ngược của N3.

::: check chk:omap-examples
1. Cho $\delta_k f = f(1/k)$ trên $C[0, 1]$. Tìm $\lVert \delta_k \rVert$. Họ này có bị chặn tại mỗi điểm không?
2. Cho $f(x) = x \sin(1/x)$ với $x > 0$ và $f(0) = 0$. Tính $T_k f$. Dãy này có bị chặn không? Nó có hội tụ không?
3. Vì sao chứng minh phần 3 của @prop:omap-polynomials không áp dụng được cho $C[0, 1]$?
:::
