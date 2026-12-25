---
title: "Phép dán"
source: content/G13-schemes/03-schemes-and-gluing/04-schm-gluing.md
source_hash: "bc08e8ca"
translator: agent
reviewed_by: ""
---

## Định lý

Một **dữ liệu dán các lược đồ** là một dữ liệu dán các không gian vành địa phương trong đó mỗi mảnh là một lược đồ (@sec:lrs-open). Nó gồm các lược đồ $X_i$, các tập mở $U_{ij} \subseteq X_i$ với $U_{ii} = X_i$, và các đẳng cấu $\varphi_{ij} : U_{ij} \to U_{ji}$ với $\varphi_{ii} = \mathrm{id}$ và $\varphi_{ji} = \varphi_{ij}^{-1}$. Với mọi $i, j, l$, chúng thỏa mãn *điều kiện đối chu trình*
$$ \varphi_{ij}(U_{ij} \cap U_{il}) = U_{ji} \cap U_{jl} \quad \text{và} \quad \varphi_{il} = \varphi_{jl} \circ \varphi_{ij} \ \text{ trên } U_{ij} \cap U_{il} . $$ {#eq:schm-cocycle}
Một vài $U_{ij}$ có thể rỗng. Với hai mảnh, điều kiện tự động đúng: trong mỗi bộ ba có hai chỉ số bằng nhau, và khi đó điều kiện chỉ nói rằng $\varphi_{ji} = \varphi_{ij}^{-1}$.

::: theorem thm:schm-glue (Phép dán các lược đồ)
Cho trước một dữ liệu dán $(X_i, U_{ij}, \varphi_{ij})$ các lược đồ.

1. Có một lược đồ $X$ và các cấu xạ $\psi_i : X_i \to X$ với các tính chất sau. Mỗi $\psi_i$ là một đẳng cấu từ $X_i$ đến một lược đồ con mở của $X$, và các tập $\psi_i(X_i)$ phủ $X$. Với mọi $i, j$ ta có $\psi_i(U_{ij}) = \psi_i(X_i) \cap \psi_j(X_j)$, và $\psi_i = \psi_j \circ \varphi_{ij}$ trên $U_{ij}$. Lược đồ $X$ cùng với các $\psi_i$ là duy nhất, sai khác một đẳng cấu duy nhất tương thích với các $\psi_i$.
2. Với mọi lược đồ $Y$, ánh xạ $f \mapsto (f \circ \psi_i)_i$ là một song ánh từ các cấu xạ $X \to Y$ đến các họ cấu xạ $f_i : X_i \to Y$ sao cho $f_i = f_j \circ \varphi_{ij}$ trên $U_{ij}$ với mọi $i, j$.
3. Ánh xạ $a \mapsto (\psi_i^\flat(a))_i$ là một đẳng cấu từ $\Gamma(X, \mathcal{O}_X)$ đến vành các họ $a_i \in \Gamma(X_i, \mathcal{O}_{X_i})$ sao cho $a_i|_{U_{ij}} = \varphi_{ij}^\flat(a_j|_{U_{ji}})$ với mọi $i, j$.
4. Cho $A$ là một vành và cho mỗi $X_i$ có một cấu xạ $\pi_i$ đến $\operatorname{Spec} A$. Nếu $\pi_i = \pi_j \circ \varphi_{ij}$ trên $U_{ij}$ với mọi $i, j$ thì có đúng một cấu xạ $\pi : X \to \operatorname{Spec} A$ sao cho $\pi \circ \psi_i = \pi_i$ với mọi $i$.
:::

::: proof
1. Theo @thm:lrs-glue-spaces ta có một không gian vành địa phương $X$ cùng với các $\psi_i$, và tính duy nhất của nó. Ta chứng tỏ rằng $X$ là một lược đồ. Cho $x \in X$. Khi đó $x = \psi_i(y)$ với một $i$ nào đó và một $y \in X_i$ nào đó. Vì $X_i$ là một lược đồ nên $y$ có một lân cận mở afin $U \subseteq X_i$. Ảnh $\psi_i(U)$ của nó là mở trong $\psi_i(X_i)$, nên nó mở trong $X$. Nó đẳng cấu với $U$ như một không gian vành địa phương, nên nó là một lân cận mở afin của $x$.
2. Đây là phần 2 của @thm:lrs-glue-spaces, vì các cấu xạ giữa các lược đồ là mọi cấu xạ giữa các không gian vành địa phương.
3. Lấy $Y = \operatorname{Spec}\mathbb{Z}[t]$ trong phần 2. Theo @thm:aff-adjunction, một cấu xạ $X \to Y$ là một phần tử của $\Gamma(X, \mathcal{O}_X)$, và phép hợp thành với $\psi_i$ là phép kéo lùi các hàm. Điều kiện $f_i = f_j \circ \varphi_{ij}$ trở thành $a_i|_{U_{ij}} = \varphi_{ij}^\flat(a_j|_{U_{ji}})$. Ánh xạ này là một đồng cấu vành, vì mỗi $\psi_i^\flat$ là một đồng cấu vành.
4. Đây là phần 2 với $Y = \operatorname{Spec} A$.
:::

::: lean thm:schm-glue
:::

Theo @thm:aff-adjunction, các $\pi_i$ trong phần 4 là các đồng cấu vành $A \to \Gamma(X_i, \mathcal{O}_{X_i})$. Vậy điều kiện nói rằng các ánh xạ chuyển là $A$-tuyến tính.

## Hai cách dán hai đường thẳng

Cho $k$ là một trường. Lấy hai đường thẳng $X_1 = \operatorname{Spec} k[t]$ và $X_2 = \operatorname{Spec} k[u]$, với $U_{12} = D(t)$ và $U_{21} = D(u)$. Có hai cách tự nhiên để dán chúng: theo $u = t$ và theo $u = 1/t$ (@fig:schm-two-gluings).

::: figure fig:schm-two-gluings {fig=g13-schm-two-gluings width=0.95}
Hai đường thẳng được dán bên ngoài các gốc của chúng. Trái: quy tắc $u = t$ đặt mỗi điểm lên điểm nằm ngay dưới nó, và hai gốc vẫn tách rời nhau tại cùng một chỗ. Phải: quy tắc $u = 1/t$ lật ngược đường thẳng thứ hai, và gốc của nó khép kín đường thẳng thứ nhất.
:::

::: example ex:schm-two-origins (Đường thẳng và mặt phẳng có hai gốc)
1. *Đường thẳng.* Dán theo $u = t$, và gọi kết quả là $X$. Theo @thm:schm-glue, một hàm toàn cục là một cặp $a(t)$, $b(u)$ với $a(t) = b(t)$ trong $k[t, t^{-1}]$. Vậy $\Gamma(X, \mathcal{O}_X) = k[t]$. Cấu xạ $u_X : X \to \operatorname{Spec} k[t]$ của @cor:aff-canonical-map gửi cả hai gốc đến điểm $(t)$. Nó không phải là đơn ánh, nên $X$ không phải là afin. Hai đường thẳng afin trong $X$ giao nhau theo $D(t)$, và tập này là afin.
2. *Mặt phẳng.* Dán hai bản sao của $\operatorname{Spec} k[x, y]$ dọc theo phần bù của các gốc bằng cấu xạ đồng nhất. Hai mặt phẳng là các tập mở afin trong kết quả, và chúng giao nhau theo mặt phẳng bỏ đi gốc tọa độ, một tập không phải là afin (@prop:aff-punctured). Vậy giao của hai tập mở afin của một lược đồ không nhất thiết là afin.
:::

Theo @thm:schm-glue, phép dán theo $u = 1/t$ cho đường thẳng xạ ảnh trên $k$. Hai lược đồ này có cùng các mảnh afin và cùng các phần giao. Chỉ có quy tắc trên phần giao là khác. Chương 6 loại trừ loại thứ nhất bằng điều kiện *tách*.

## Không gian xạ ảnh

Trong G7, $\mathbb{P}^n$ được phủ bởi $n + 1$ [[standard-affine-piece|mảnh afin chuẩn]] $U_i$, và các tọa độ trên $U_i$ là các thương $x_j/x_i$ (@def:pvar-piece). Ta lấy các mảnh này, với hệ số trong một vành $A$ bất kỳ. Để thấy rằng điều kiện đối chu trình đúng, ta đặt mọi vành vào trong một vành lớn. Đặt
$$ L = A[x_0^{\pm 1}, \dots, x_n^{\pm 1}] , \qquad A_i = A\Bigl[ \frac{x_0}{x_i}, \dots, \frac{x_n}{x_i} \Bigr] \subseteq L . $$ {#eq:schm-pieces}
Có $n$ thương $x_j/x_i$ với $j \ne i$, và chúng độc lập đại số trên $A$. Vậy $A_i$ là một vành đa thức theo $n$ biến. Với $i \ne j$ ta có $x_l/x_j = (x_l/x_i)(x_j/x_i)^{-1}$. Do đó
$$ A_i\Bigl[\Bigl( \frac{x_j}{x_i} \Bigr)^{-1}\Bigr] = A_j\Bigl[\Bigl( \frac{x_i}{x_j} \Bigr)^{-1}\Bigr] =: A_{ij} \qquad \text{như các vành con của } L . $$ {#eq:schm-overlap}

::: definition def:schm-projective-space (Không gian xạ ảnh trên một vành) {lean="none: Mathlib không có không gian xạ ảnh trên một vành như một lược đồ"}
Cho $A$ là một vành và $n \ge 0$. Đặt $U_i = \operatorname{Spec} A_i$ với $i = 0, \dots, n$, đặt $U_{ij} = D(x_j/x_i) = \operatorname{Spec} A_{ij} \subseteq U_i$, và cho $\varphi_{ij} : U_{ij} \to U_{ji}$ là cấu xạ ứng với ánh xạ đồng nhất của $A_{ij}$. Lược đồ $\mathbb{P}^n_A$ được dán từ dữ liệu này gọi là **không gian xạ ảnh n chiều trên một vành** $A$. Nó có một cấu xạ $\mathbb{P}^n_A \to \operatorname{Spec} A$.
:::

*Điều kiện đối chu trình* đúng vì lý do sau. Tập $U_{ij} \cap U_{il}$ là phổ của vành con $A_{ijl} \subseteq L$ sinh bởi $A_{ij}$ và $A_{il}$. Vành này đối xứng theo $i$, $j$ và $l$, và cả ba cấu xạ trên đó được cho bởi ánh xạ đồng nhất của $A_{ijl}$. Các vành $A_{ij}$ chứa $A$, và các ánh xạ chuyển là $A$-tuyến tính, nên phần 4 của @thm:schm-glue cho cấu xạ đến $\operatorname{Spec} A$. Trong @fig:schm-p2 ta thấy ba mảnh với $n = 2$.

::: figure fig:schm-p2 {fig=g13-schm-p2 width=0.95}
Mặt phẳng xạ ảnh từ ba mặt phẳng afin. Trái: các điểm của $\mathbb{P}^2(\mathbb{F}_2)$, với bốn điểm của $U_0$ và ba điểm nằm ngoài nó. Phải: các vành của các mảnh, của các phần giao và của phần giao bộ ba, tất cả đều là các vành con của $L$.
:::

Nếu $A = k$ là một trường thì tập $\mathbb{P}^n_k(k)$ gồm các $k$-cấu xạ $\operatorname{Spec} k \to \mathbb{P}^n_k$ là không gian xạ ảnh của G7. Nếu $A = 0$ thì mọi $U_i$ đều rỗng, và $\mathbb{P}^n_0 = \varnothing$. Với $n = 0$ có một mảnh $\operatorname{Spec} A$. Một đồng cấu $A \to B$ cho một cấu xạ $\mathbb{P}^n_B \to \mathbb{P}^n_A$, được dán từ các cấu xạ $\operatorname{Spec} B_i \to \operatorname{Spec} A_i$.

::: proposition prop:schm-projective-functions (Các hàm trên không gian xạ ảnh) {lean="none: phát biểu dùng không gian xạ ảnh trên một vành như một lược đồ, mà Mathlib không có"}
Cho $A$ là một vành và $n \ge 0$. Khi đó $\Gamma(\mathbb{P}^n_A, \mathcal{O}) = A$. Nếu $n \ge 1$ và $A \ne 0$ thì $\mathbb{P}^n_A$ không phải là afin.
:::

::: proof
Theo phần 3 của @thm:schm-glue, một hàm toàn cục là một họ các $a_i \in A_i$ với $a_i = a_j$ trong $A_{ij} \subseteq L$. Vậy nó là một phần tử của $\bigcap_i A_i$. Vành $L$ là một $A$-môđun tự do với cơ sở gồm các đơn thức $x^e = x_0^{e_0} \cdots x_n^{e_n}$ với $e \in \mathbb{Z}^{n+1}$. Môđun con $A_i$ được sinh bởi các đơn thức có $e_0 + \dots + e_n = 0$ và $e_j \ge 0$ với mọi $j \ne i$. Với $n \ge 1$, một phần tử của $A_0 \cap A_1$ chỉ có các đơn thức với mọi $e_j \ge 0$ và có tổng $0$, nên chỉ có đơn thức $1$. Với $n = 0$ ta có $A_0 = A$.

Cho $n \ge 1$, cho $\mathfrak{m}$ là một iđêan tối đại của $A$, và giả sử $\mathbb{P}^n_A$ là afin. Khi đó $\mathbb{P}^n_A \to \operatorname{Spec} A$ là một đẳng cấu (@cor:aff-canonical-map). Nhưng $U_0 = \operatorname{Spec} A[t_1, \dots, t_n]$ có hai điểm khác nhau $(\mathfrak{m}, t_1, t_2, \dots, t_n)$ và $(\mathfrak{m}, t_1 - 1, t_2, \dots, t_n)$ nằm trên $\mathfrak{m}$.
:::

Trên một trường đóng đại số, G7 đã chứng minh rằng một hàm chính quy trên một đa tạp xạ ảnh bất khả quy là hằng (@cor:mrat-constant). Ở đây ta so sánh các đơn thức, và vành hệ số không đóng vai trò gì. Chương 7 dựng $\mathbb{P}^n_A$ trong một bước từ vành phân bậc $A[x_0, \dots, x_n]$.

::: check chk:schm-gluing
1. Dán hai bản sao của $\operatorname{Spec} k[t]$ dọc theo $U_{12} = U_{21} = \varnothing$. Bạn được gì? Nó có phải là afin không?
2. Cho $A \ne 0$. Trong số $x_1/x_0$, $x_0/x_1$ và $x_2/x_1$, những phần tử nào nằm trong $A_{12}$, và những phần tử nào khả nghịch ở đó?
3. Vành $\Gamma(\mathbb{P}^2_{\mathbb{Z}/6}, \mathcal{O})$ là gì? Không gian $\mathbb{P}^2_{\mathbb{Z}/6}$ có liên thông không?
4. Ba mảnh $X_1 = X_2 = X_3 = \operatorname{Spec} k[t]$ được dán dọc theo $D(t)$ trong mỗi cặp, với $\varphi_{12}$ và $\varphi_{23}$ cho bởi $t \mapsto t^{-1}$. Khi đó $\varphi_{13}$ phải là gì?
:::
