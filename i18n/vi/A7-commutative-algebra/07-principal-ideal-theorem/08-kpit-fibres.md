---
title: "Thớ"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/08-kpit-fibres.md
source_hash: "88ab8352"
translator: agent
reviewed_by: ""
---

Cho $\varphi : (A, \mathfrak{m}, k) \to (B, \mathfrak{n}, l)$ là một đồng cấu địa phương giữa các vành địa phương, nghĩa là $\varphi(\mathfrak{m}) \subseteq \mathfrak{n}$. Theo @thm:lclz-fibre, các iđêan nguyên tố của $B$ nằm trên $\mathfrak{m}$ tương ứng với các iđêan nguyên tố của $B \otimes_A k = B/\mathfrak{m}B$. Chiều của $B$ không vượt quá chiều của $A$ cộng với chiều của thớ trên điểm đóng.

::: proposition prop:kpit-fibre-dimension (Chiều và thớ)
Cho $\varphi : (A, \mathfrak{m}, k) \to (B, \mathfrak{n}, l)$ là một đồng cấu địa phương giữa các vành địa phương Noether. Khi đó
$$ \dim B \le \dim A + \dim B/\mathfrak{m}B . $$ {#eq:kpit-fibre}
:::

::: proof
Cho $d = \dim A$ và $e = \dim B/\mathfrak{m}B$, cả hai đều hữu hạn theo @cor:kpit-local-finite. Theo @thm:kpit-converse, phần 2, có $x_1, \dots, x_d \in \mathfrak{m}$ với $\operatorname{rad}(x_1, \dots, x_d) = \mathfrak{m}$. Theo @prop:nart-radical-power, $\mathfrak{m}^r \subseteq (x_1, \dots, x_d)$ với một $r$ nào đó. Tương tự, áp dụng cho vành địa phương $B/\mathfrak{m}B$, có $y_1, \dots, y_e \in \mathfrak{n}$ và $t \ge 1$ với $\mathfrak{n}^t \subseteq \mathfrak{m}B + (y_1, \dots, y_e)$. Cho $K$ là iđêan của $B$ sinh bởi các $\varphi(x_i)$ và các $y_j$. Khi đó
$$ \mathfrak{n}^{tr} \subseteq (\mathfrak{m}B + (y_1, \dots, y_e))^r \subseteq \mathfrak{m}^r B + (y_1, \dots, y_e) \subseteq K . $$
Vậy $\mathfrak{n}$ là iđêan nguyên tố duy nhất chứa $K$, và $K$ có $d + e$ phần tử sinh. Theo @thm:kpit-height, $\dim B = \operatorname{ht}(\mathfrak{n}) \le d + e$.
:::

::: lean prop:kpit-fibre-dimension
:::

::: example ex:kpit-blow-up (Một thớ quá lớn)
Cho $A$ là $k[x, y]$ địa phương hóa tại $(x, y)$, và $B$ là $k[x, u]$ địa phương hóa tại $(x, u)$. Cho $\varphi$ gửi $x$ thành $x$ và $y$ thành $xu$. Khi đó $\mathfrak{m}B = (x, xu) = (x)$, và $B/\mathfrak{m}B$ là $k[u]$ địa phương hóa tại $(u)$, có chiều $1$. Vậy @eq:kpit-fibre trở thành $2 \le 2 + 1$, một bất đẳng thức ngặt. Ánh xạ $(x, u) \mapsto (x, xu)$ ép cả đường thẳng $x = 0$ về gốc tọa độ (@fig:kpit-fibre).
:::

::: figure fig:kpit-fibre {fig=a7-kpit-fibre width=0.85}
Ánh xạ $(x, u) \mapsto (x, xu)$ của @ex:kpit-blow-up. Các đường thẳng nằm ngang $u = c$ của mặt phẳng trong (a) đi đến các đường thẳng $y = cx$ qua gốc tọa độ trong (b). Đường thẳng $x = 0$, vẽ đậm, đi đến gốc tọa độ. Nó là thớ trên gốc tọa độ, có chiều $1$.
:::

Đẳng thức xảy ra trong @eq:kpit-fibre khi $\varphi$ có tính đi xuống, cho các iđêan nguyên tố của $B$ và co của chúng về $A$. Chương 12 chứng minh đẳng thức cho các đồng cấu phẳng, vốn có tính đi xuống. Đẳng thức không xảy ra với ánh xạ của @ex:kpit-blow-up, nên ánh xạ này không có tính đi xuống, và do đó nó không phẳng.

@fig:kpit-map tổng hợp các kết quả của chương.

::: figure fig:kpit-map {fig=a7-kpit-map width=0.95}
Toàn bộ chương trong một hình. Định lý iđêan chính cho tiêu chuẩn phân tích duy nhất và định lý độ cao, và định lý độ cao cho tính hữu hạn của chiều các vành địa phương. Tính tránh nguyên tố và định lý độ cao cho định lý đảo. Từ định lý đảo suy ra chiều của $A[x]$, và cùng với kết quả địa phương, suy ra chặn cho các thớ.
:::

::: check chk:kpit-fibres
1. Cho $A = B = k[t]_{(t)}$ và cho $\varphi$ gửi $t$ thành $t^2$. Tìm $B/\mathfrak{m}B$, và kiểm tra @eq:kpit-fibre.
2. Liệt kê các iđêan nguyên tố của $B$ nằm trên $\mathfrak{m}$ trong @ex:kpit-blow-up.
:::
