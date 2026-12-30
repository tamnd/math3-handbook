---
title: "Bài tập"
source: content/G27-dimension-and-continua/02-paracompact-spaces/exercises.md
source_hash: "b2dcdfb2"
translator: agent
reviewed_by: ""
---

::: exercise exr:pcpt-closed-subset {level=1}
Cho $X$ paracompact và $F \subseteq X$ đóng. Chỉ ra rằng $F$ paracompact. Sau đó chỉ ra rằng tập con mở $[0, \omega_1)$ của không gian compact $[0, \omega_1]$ không paracompact.
:::

::: exercise exr:pcpt-discrete-family {level=1}
Chỉ ra rằng một họ rời rạc là hữu hạn địa phương, và một họ hữu hạn địa phương là hữu hạn điểm. Chỉ ra rằng các khoảng $(\tfrac{1}{n+1}, \tfrac1n)$ với $n \ge 1$ tạo thành một họ hữu hạn điểm trong $\mathbb{R}$ nhưng không hữu hạn địa phương.
:::

::: exercise exr:pcpt-two-sets {level=1}
Cho $\mathcal{U} = \{ U, V \}$ là một phủ mở của $X$ bởi các tập khác rỗng với $U \cap V \neq \emptyset$, và cho $(\varphi_U, \varphi_V)$ là một phân hoạch đơn vị phụ thuộc phủ đó. Hãy mô tả $N(\mathcal{U})$. Đồng nhất $|N(\mathcal{U})|$ với $[0, 1]$ qua $t \mapsto t_V$, và chỉ ra rằng ánh xạ chính tắc trở thành $\varphi_V$. Điều gì thay đổi khi $U \cap V = \emptyset$?
:::

::: exercise exr:pcpt-bary-interval {level=1}
Trên $[0, 1]$, cho $\mathcal{U} = \{ [0, \tfrac12), (\tfrac14, \tfrac34), (\tfrac12, 1] \}$, và cho $\mathcal{V}$ là phủ bởi các tập $(\tfrac{j-1}{8}, \tfrac{j+1}{8}) \cap [0, 1]$ với $j = 0, \ldots, 8$. Chỉ ra rằng $\mathcal{V}$ là một phủ mịn hơn trọng tâm của $\mathcal{U}$ nhưng không phải là một phủ mịn hơn hình sao. Tìm một phủ mịn hơn hình sao mở của $\mathcal{U}$.
:::

::: exercise exr:pcpt-sigma-compact {level=2}
Cho $X$ là một không gian Hausdorff compact địa phương và là hợp của đếm được tập compact. Chỉ ra rằng mỗi phủ mở của $X$ có một phủ mịn hơn mở hữu hạn địa phương gồm các tập có bao đóng compact. Hãy dùng các tập compact $K_1 \subseteq K_2 \subseteq \cdots$ có hợp là $X$ và $K_n$ nằm trong phần trong của $K_{n+1}$.
:::

::: exercise exr:pcpt-sorgenfrey-disjoint {level=2}
Chỉ ra rằng mỗi phủ mở của đường thẳng Sorgenfrey $\mathbb{R}_{\ell}$ có một phủ mịn hơn gồm các tập mở đôi một rời nhau. Hãy làm mịn bằng các khoảng $[a, b)$, dùng sự kiện $\mathbb{R}_{\ell}$ là Lindelöf (@prop:sax-sorgenfrey), và để ý rằng $[a, b)$ đóng. Từ đó suy ra một lần nữa rằng $\mathbb{R}_{\ell}$ paracompact.
:::

::: exercise exr:pcpt-star-of-star {level=2}
Cho $\mathcal{W}$ là một phủ mịn hơn hình sao của $\mathcal{V}$, và $\mathcal{V}$ là một phủ mịn hơn hình sao của $\mathcal{U}$. Chỉ ra rằng với mỗi $W \in \mathcal{W}$, tập $\operatorname{St}(\operatorname{St}(W, \mathcal{W}), \mathcal{W})$ nằm trong một tập của $\mathcal{U}$.
:::

::: exercise exr:pcpt-star-finite {level=2}
Một phủ là *hữu hạn sao* khi mỗi tập của phủ chỉ giao hữu hạn tập của phủ. Chỉ ra rằng trong thần kinh của một phủ hữu hạn sao, mỗi đỉnh chỉ nằm trong hữu hạn đơn hình. Sau đó chỉ ra rằng phủ của không gian rời rạc $\mathbb{N}$ bởi $\mathbb{N}$ và các tập $\{ n \}$ là hữu hạn địa phương, nhưng đỉnh $\mathbb{N}$ của thần kinh của nó nằm trong vô hạn cạnh.
:::

::: exercise exr:pcpt-two-partitions {level=2}
Cho $(\varphi_s)$ và $(\psi_s)$ là hai phân hoạch đơn vị cùng phụ thuộc một phủ mở $\mathcal{U} = (U_s)_{s \in S}$ bởi các tập khác rỗng, với các ánh xạ chính tắc $\varphi$ và $\psi$. Chỉ ra rằng $H(x, \lambda) = (1 - \lambda) \varphi(x) + \lambda \psi(x)$ là một ánh xạ liên tục $X \times [0, 1] \to |N(\mathcal{U})|_w$. Hãy áp dụng @thm:pcpt-nerve-map cho một phủ của $X \times [0, 1]$. Vậy ánh xạ chính tắc là duy nhất sai khác đồng luân.
:::

::: exercise exr:pcpt-sigma-compact-regular {level=2}
Chỉ ra rằng hợp của đếm được không gian con compact là Lindelöf. Suy ra rằng một không gian như vậy là paracompact nếu nó chính quy. Hãy cho một ví dụ không compact địa phương.
:::

::: exercise exr:pcpt-selection-line {level=2}
Cho $X$ paracompact và Hausdorff, và cho $a, b \colon X \to \mathbb{R}$ với $a \le b$, $a$ nửa liên tục trên và $b$ nửa liên tục dưới.

1. Chỉ ra rằng $\Phi(x) = [a(x), b(x)]$ nửa liên tục dưới theo nghĩa của Mục 2.8.
2. Cho $\varepsilon > 0$. Dùng một phân hoạch đơn vị để tìm một hàm liên tục $f$ với $a - \varepsilon < f < b + \varepsilon$.
3. Áp dụng bước 2 với $\varepsilon = 2^{-n-1}$ cho $\Phi_n(x) = [\max(a, f_n - 2^{-n}), \min(b, f_n + 2^{-n})]$ để tìm $f_{n+1}$, và chỉ ra rằng các hàm $f_n$ hội tụ đều tới một hàm liên tục $f$ với $a \le f \le b$.
:::

::: exercise exr:pcpt-torus-nerve {level=2 compute=true}
Phủ mặt xuyến $(\mathbb{R} / 4 \mathbb{Z})^2$ bởi $16$ hình vuông mở $(i, i + 2) \times (j, j + 2)$. Dùng `TorusSquares`, `Nerve`, `FVector` và `Homology` của examples/G27/nerves để tìm số đơn hình của thần kinh và đồng điều của nó trên $\mathbb{Z}$. Hãy giải thích các con số này bằng tay, và so sánh đồng điều với định lý thần kinh của Mục 2.9.
:::

::: exercise exr:pcpt-collectionwise {level=3}
Một không gian $T_1$ là *chuẩn tắc theo họ* khi với mỗi họ rời rạc $(F_s)_{s \in S}$ gồm các tập đóng, có các tập mở đôi một rời nhau $U_s \supseteq F_s$. Chỉ ra rằng mỗi không gian Hausdorff paracompact là chuẩn tắc theo họ.
:::

::: exercise exr:pcpt-long-line {level=3}
Cho $L$ là đường thẳng dài của @prop:metz-long-line. Trước hết hãy kiểm tra rằng mỗi dãy tăng trong $L$ hội tụ tới cận trên đúng của nó trong $L$.

1. Cho $f \colon L \to \mathbb{R}$ liên tục. Chỉ ra rằng $f$ là hằng trên một tập $\{ p : p \ge q \}$.
2. Cho $g$ là một ánh xạ liên tục từ $L$ vào một không gian mêtric $M$. Chỉ ra rằng $g$ là hằng trên một tập $\{ p : p \ge q \}$. Vậy không có ánh xạ liên tục đơn ánh nào từ $L$ vào một không gian mêtric.
:::

::: exercise exr:pcpt-dowker {level=4 source=dowker1951}
Một không gian là *paracompact đếm được* khi mỗi phủ mở đếm được có một phủ mịn hơn mở hữu hạn địa phương. Chỉ ra rằng nếu $X \times [0, 1]$ chuẩn tắc thì $X$ chuẩn tắc và paracompact đếm được. Trước hết, với các tập đóng $F_1 \supseteq F_2 \supseteq \cdots$ của $X$ có giao rỗng, hãy tìm các tập mở $G_n \supseteq F_n$ với $\bigcap_n \overline{G_n} = \emptyset$.
:::

::: exercise exr:pcpt-closed-lean {level=2 lean=true}
Chứng minh trong Lean rằng một tập con đóng của một không gian paracompact là paracompact.

```lean
import Mathlib

example {X : Type*} [TopologicalSpace X] [ParacompactSpace X] (s : Set X)
    (hs : IsClosed s) : ParacompactSpace s := by
  sorry
```

Phép bao hàm của một tập đóng là một phép nhúng đóng. Hãy tìm một bổ đề chuyển `ParacompactSpace` dọc theo một phép nhúng đóng.
:::

## Cùng trao đổi

- Tính compact đòi hỏi một phủ con hữu hạn, còn tính paracompact đòi hỏi một phủ mịn hơn hữu hạn địa phương. Hãy giải thích cho một người bạn vì sao điều kiện thứ hai không đòi hỏi một phủ con, bằng phủ của $\mathbb{R}$ bởi các khoảng $(-n, n)$.
- Chứng minh của @thm:pcpt-stone-star chọn chỉ số $\alpha(x)$ bằng cách xét mọi tầng $m$. Điều gì hỏng nếu ta lấy $\alpha$ nhỏ nhất với $x \in U_\alpha$?
- Tích của một không gian Hausdorff paracompact và một không gian compact là paracompact, còn tích của hai bản sao của $\mathbb{R}_{\ell}$ thì không. Bước nào của @thm:pcpt-product-compact hỏng với $\mathbb{R}_{\ell} \times \mathbb{R}_{\ell}$?
- *Dạy lại cho người khác.* Vẽ phủ của $[0, 3]$ trong @ex:pcpt-interval-canonical và đồ thị của phân hoạch đơn vị của nó lên bảng. Rồi lần theo ánh xạ chính tắc dọc đường đi gồm các cạnh, và chỉ ra nơi nó dừng lại.
- Dự án: Mở rộng examples/G27/nerves cho các phủ của mặt cầu bởi các chỏm cầu, và tìm phủ nhỏ nhất bởi các chỏm cầu mà thần kinh của nó có đồng điều của mặt cầu.
