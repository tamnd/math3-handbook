---
title: Định lý Nagata-Smirnov
source: content/G1-topology/10-metrization/05-metz-nagata-smirnov.md
source_hash: "9cd1a715"
translator: agent
reviewed_by: ""
---

Định lý Urysohn đòi một cơ sở đếm được. Một không gian mêtric có một cơ sở có thể không đếm được nhưng vẫn đếm được theo một nghĩa yếu hơn: nó là hợp của đếm được họ hữu hạn địa phương.

::: definition def:metz-sigma-locally-finite (Họ $\sigma$-hữu hạn địa phương)
Một họ các tập con của một không gian là **σ-hữu hạn địa phương** khi nó là hợp của đếm được họ hữu hạn địa phương.
:::

::: lean def:metz-sigma-locally-finite
:::

Một họ đếm được $\{ A_1, A_2, \dots \}$ là σ-hữu hạn địa phương, vì mỗi họ một tập $\{ A_n \}$ là hữu hạn địa phương. Vậy một không gian thỏa tiên đề đếm được thứ hai có một cơ sở σ-hữu hạn địa phương.

::: proposition prop:metz-metric-basis (Cơ sở của không gian mêtric)
Một không gian khả mêtric có một cơ sở σ-hữu hạn địa phương.
:::

::: proof
Cố định một mêtric tương thích. Với mỗi $n \ge 1$ các quả cầu bán kính $1/n$ phủ $X$, và theo @thm:metz-stone phủ này có một phủ mịn hơn mở hữu hạn địa phương $\mathcal{B}_n$. Cho $\mathcal{B}$ là hợp của các họ $\mathcal{B}_n$. Cho $W$ mở và $x \in W$, và chọn $n$ với $B(x, 2/n) \subseteq W$. Có một $V \in \mathcal{B}_n$ chứa $x$, và $V \subseteq B(y, 1/n)$ với một $y$ nào đó. Mỗi điểm của $V$ cách $x$ một khoảng nhỏ hơn $2/n$, nên $x \in V \subseteq W$. Vậy $\mathcal{B}$ là một cơ sở.
:::

## Định lý

::: theorem thm:metz-nagata-smirnov (Định lý mêtric hóa Nagata-Smirnov)
Một không gian là khả mêtric đúng khi nó chính quy và có một cơ sở σ-hữu hạn địa phương.
:::

Một chiều là @prop:metz-metric-basis, với tính chính quy lấy từ @prop:metz-necessary. Với chiều kia, cho $X$ chính quy với một cơ sở $\mathcal{B} = \bigcup_n \mathcal{B}_n$, mỗi $\mathcal{B}_n$ hữu hạn địa phương. Chứng minh đi theo chứng minh của @thm:metz-urysohn, qua ba bước.

1. Mỗi tập mở của $X$ là hợp của đếm được tập đóng, và $X$ chuẩn tắc. Chứng minh là chứng minh của @thm:sax-lindelof-normal, với các hợp của các họ hữu hạn địa phương các tập đóng thay cho các hợp đếm được; @lem:metz-closure-union giữ cho các hợp này đóng.
2. Với mỗi $B \in \mathcal{B}_n$ có một hàm liên tục $f_B \colon X \to [0, 1/n]$ dương đúng trên $B$.
3. Cho $J = \mathcal{B}$, và ánh xạ $X$ vào $[0, 1]^J$ bởi $F(x) = (f_B(x))_{B \in J}$. Trang bị cho $[0, 1]^J$ mêtric $\rho(s, t) = \sup_{B \in J} |s_B - t_B|$. Tính hữu hạn địa phương và cận $1/n$ làm cho $F$ liên tục theo $\rho$, và lập luận của @lem:metz-embedding làm cho nó là một phép nhúng.

Mêtric $\rho$ cho $[0, 1]^J$ một tôpô mịn hơn tôpô tích. Với $J$ đếm được, tôpô tích khả mêtric và bước 3 có thể dùng nó, nhưng với $J$ không đếm được thì không, theo @prop:metz-uncountable-product. Munkres, Mục 40, trình bày chi tiết.

## Định lý Bing và định lý Smirnov

Một họ là *rời rạc* khi mỗi điểm có một lân cận giao nhiều nhất một tập của họ. Chứng minh của Rudin cho @thm:metz-stone cho các họ $\{ V_{\alpha, n} \}_\alpha$ với các tập cách nhau hơn $2^{-n}$. Một họ như vậy là rời rạc, và cùng với chứng minh của @prop:metz-metric-basis điều này cho một cơ sở σ-rời rạc. Bing đã chứng minh chiều ngược lại năm 1951.

::: theorem thm:metz-bing (Định lý mêtric hóa Bing)
Một không gian là khả mêtric đúng khi nó chính quy và có một cơ sở là hợp của đếm được họ rời rạc.
:::

Một họ rời rạc là hữu hạn địa phương, nên điều kiện của Bing mạnh hơn điều kiện của Nagata và Smirnov, và hai định lý cho cùng một lớp không gian. Định lý thứ ba dựng một mêtric từ các mêtric địa phương.

::: definition def:metz-locally-metrizable (Không gian khả mêtric địa phương)
Một không gian là *khả mêtric địa phương* khi mỗi điểm có một lân cận mở khả mêtric với tư cách không gian con.
:::

::: lean def:metz-locally-metrizable
:::

::: theorem thm:metz-smirnov (Định lý mêtric hóa Smirnov) {lean="none: thư viện này chỉ có một chiều, rằng không gian mêtric hoá được có các tính chất này, chưa có chiều ngược lại"}
Một không gian Hausdorff paracompact là khả mêtric đúng khi nó khả mêtric địa phương.
:::

::: proof
Một không gian khả mêtric thì khả mêtric địa phương. Với chiều ngược lại, cho $X$ là Hausdorff paracompact và khả mêtric địa phương. Các tập mở khả mêtric phủ $X$. Cho $\mathcal{C}$ là một phủ mịn hơn mở hữu hạn địa phương; mỗi $C \in \mathcal{C}$ nằm trong một tập mở khả mêtric, nên nó khả mêtric, với một mêtric $d_C$. Với $m \ge 1$ cho $\mathcal{A}_m$ là phủ của $X$ bởi mọi quả cầu $B_C(y, 1/m)$ với $C \in \mathcal{C}$ và $y \in C$. Các quả cầu này mở trong $C$, nên chúng mở trong $X$. Cho $\mathcal{D}_m$ là một phủ mịn hơn mở hữu hạn địa phương của $\mathcal{A}_m$, và $\mathcal{D}$ là hợp của các họ $\mathcal{D}_m$. Khi đó $\mathcal{D}$ là σ-hữu hạn địa phương.

Nó là một cơ sở. Cho $W$ mở và $x \in W$. Chỉ có hữu hạn tập $C_1, \dots, C_k$ của $\mathcal{C}$ chứa $x$. Với mỗi $l$, tập $W \cap C_l$ mở trong $C_l$, nên có $\varepsilon_l > 0$ với $B_{C_l}(x, \varepsilon_l) \subseteq W$. Chọn $m$ với $2/m < \varepsilon_l$ với mọi $l$. Có một $D \in \mathcal{D}_m$ chứa $x$, và $D \subseteq B_C(y, 1/m)$ với một $C$ và một $y$ nào đó. Khi đó $x \in C$, nên $C = C_l$ với một $l$ nào đó, và $D \subseteq B_{C_l}(x, 2/m) \subseteq W$. Theo @thm:metz-paracompact-normal không gian $X$ chuẩn tắc, do đó chính quy, và @thm:metz-nagata-smirnov cho thấy nó khả mêtric.
:::

@fig:metz-theorems tập hợp bốn định lý mêtric hóa của chương này.

::: figure fig:metz-theorems {fig=g1-metz-theorems width=0.95}
Bốn con đường tới một mêtric. Urysohn cần một cơ sở đếm được, Nagata và Smirnov cần một cơ sở σ-hữu hạn địa phương, và Bing cần một cơ sở σ-rời rạc, mỗi định lý đều kèm tính chính quy. Định lý địa phương của Smirnov cần tính paracompact và các mêtric địa phương. Ba điều kiện sau cùng cũng đúng với mọi không gian khả mêtric.
:::

## Đường thẳng dài

Tính paracompact trong @thm:metz-smirnov là cần thiết. Cho $L = [0, \omega_1) \times [0, 1)$ với thứ tự từ điển: $(\alpha, s) < (\beta, t)$ khi $\alpha < \beta$, hoặc $\alpha = \beta$ và $s < t$. Với tôpô thứ tự của nó, $L$ là đường thẳng dài. Nó gồm một bản sao của $[0, 1)$ cho mỗi số thứ tự đếm được, nối tiếp nhau (@fig:metz-long-line).

::: figure fig:metz-long-line {fig=g1-metz-long-line width=1.0}
Đường thẳng dài: một bản sao của $[0, 1)$ cho mỗi số thứ tự đếm được, theo thứ tự. Mỗi điểm nằm dưới một điểm $(\alpha + 1, 0)$ nào đó, và các điểm dưới $(\alpha + 1, 0)$ tạo thành một bản sao của $[0, 1)$. Các điểm $(\alpha, 0)$ tạo thành một bản sao đóng của $[0, \omega_1)$, và chúng không có cận trên trong $L$.
:::

::: proposition prop:metz-long-line (Đường thẳng dài)
Đường thẳng dài $L$ là Hausdorff và khả mêtric địa phương. Nó không khả mêtric, và do đó không paracompact.
:::

::: proof
Cho $p < q$ trong $L$. Nếu có một $r$ nằm giữa chúng thì các tia dưới $r$ và trên $r$ tách $p$ và $q$; nếu không, các tia dưới $q$ và trên $p$ tách chúng. Vậy $L$ là Hausdorff. Mỗi điểm nằm trong tập mở gồm các điểm dưới một điểm $(\alpha + 1, 0)$ nào đó, và @exr:metz-long-line chỉ ra rằng tập này đồng phôi với $[0, 1)$. Vậy $L$ khả mêtric địa phương.

Tập $S$ các điểm $(\alpha, 0)$ là đóng: phần bù của nó là hợp của các khoảng mở giữa $(\alpha, 0)$ và $(\alpha + 1, 0)$. Với tôpô con, $S$ đồng phôi với $[0, \omega_1)$, qua ánh xạ $(\alpha, 0) \mapsto \alpha$. Không gian $[0, \omega_1)$ không khả mêtric (Mục 1), nên $S$ không khả mêtric, và $L$ cũng vậy. Theo @thm:metz-smirnov, $L$ không paracompact.
:::

Cùng lập luận đó cho thấy $[0, \omega_1)$ không paracompact. Mỗi khoảng $[0, \alpha]$ với $\alpha$ đếm được là mở, compact và Hausdorff. Nó đếm được và thỏa tiên đề đếm được thứ nhất (@exr:sax-well-ordered-1c), nên các cơ sở lân cận của các điểm của nó gộp lại thành một cơ sở đếm được, và nó khả mêtric theo @exr:metz-compact. Vậy $[0, \omega_1)$ khả mêtric địa phương và không khả mêtric. Đường thẳng dài là ví dụ chuẩn về một không gian trông giống một khoảng của $\mathbb{R}$ gần mỗi điểm mà vẫn không khả mêtric. Tiên đề đếm được thứ hai trong định nghĩa đa tạp (@def:ury-manifold) loại nó ra.

::: check chk:metz-nagata-smirnov
1. Họ mọi tập một điểm của $\mathbb{R}$ có rời rạc không? Nó có σ-hữu hạn địa phương trong $\mathbb{R}$ không?
2. Hãy cho một cơ sở σ-hữu hạn địa phương của một không gian rời rạc không đếm được.
3. Điều kiện nào của @thm:metz-smirnov không thỏa với đường thẳng có hai gốc?
:::
