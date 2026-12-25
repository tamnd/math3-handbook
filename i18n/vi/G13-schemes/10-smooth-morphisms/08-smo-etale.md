---
title: "Cấu xạ étale và cấu xạ không phân nhánh"
source: content/G13-schemes/10-smooth-morphisms/08-smo-etale.md
source_hash: "8601092b"
translator: agent
reviewed_by: ""
---

## Số chiều tương đối bằng không

Ánh xạ $z \mapsto z^2$ của $\mathbb{C}$ là một phép phủ bên ngoài $0$: trên mỗi đĩa nhỏ có hai bản sao của nó. Trong tôpô Zariski không có những bản sao như vậy, vì các tập mở quá lớn. Đạo hàm vẫn thấy được rằng không có gì bị gấp lại.

::: definition def:smo-etale (Étale và không phân nhánh)
Một cấu xạ $f : X \to S$ là *étale* tại $x$ nếu nó trơn tại $x$ với số chiều tương đối $0$. Nó là *không phân nhánh* tại $x$ nếu nó có kiểu hữu hạn địa phương gần $x$ và $(\Omega_{X/S})_x = 0$. Nó là một **cấu xạ étale** hoặc một **cấu xạ không phân nhánh các lược đồ** nếu nó như vậy tại mỗi điểm.
:::

::: lean def:smo-etale
:::

Vậy étale có nghĩa là về mặt địa phương $X$ được cho bởi $n$ phương trình với $n$ ẩn, với một định thức Jacobi khả nghịch. Một cấu xạ étale là không phân nhánh, theo @prop:smo-locally-free. Với từ “không phân nhánh”, Stacks Project đòi hỏi “kiểu hữu hạn địa phương” như ta làm [@stacksproject2026], còn [@grothendieck1967] đòi hỏi “trình bày hữu hạn địa phương”. Trên một lược đồ cơ sở Noether địa phương, hai điều này như nhau.

::: proposition prop:smo-unramified (Không phân nhánh tại một điểm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f : X \to S$ có kiểu hữu hạn địa phương, $x \in X$ và $s = f(x)$. Khi đó $f$ không phân nhánh tại $x$ khi và chỉ khi $\mathfrak{m}_x = \mathfrak{m}_s\mathcal{O}_{X,x}$ và $\kappa(x)$ là một mở rộng hữu hạn tách được của $\kappa(s)$. Nếu $S$ là phổ của một trường thì không phân nhánh tại $x$ và étale tại $x$ là như nhau.
:::

::: proof
Gọi $X_s$ là thớ. Bó $\Omega_{X/S}$ có kiểu hữu hạn. Vậy theo @prop:qcoh-nakayama và @prop:smo-sheaf-rules, $f$ không phân nhánh tại $x$ khi và chỉ khi $\operatorname{rk}_x\Omega_{X_s/\kappa(s)} = 0$. Ta cũng có $\mathcal{O}_{X_s,x} = \mathcal{O}_{X,x}/\mathfrak{m}_s\mathcal{O}_{X,x}$. Vậy ta có thể lấy $S = \operatorname{Spec} k$ với một trường $k$, và $X = X_s$.

Nếu $\operatorname{rk}_x\Omega_{X/k} = 0$ thì cả hai vế của @eq:smo-jacobian-criterion là $0$. Vậy $X$ trơn tại $x$ với số chiều tương đối $0$, và $\mathcal{O}_{X,x}$ là chính quy với số chiều $0$, tức là một trường. Trường này là $\kappa(x)$, và $\Omega_{\kappa(x)/k} = 0$. Theo @prop:smo-fields, $\kappa(x)/k$ là hữu hạn và tách được. Ngược lại, nếu $\mathcal{O}_{X,x} = \kappa(x)$ là hữu hạn và tách được trên $k$ thì $(\Omega_{X/k})_x = \Omega_{\kappa(x)/k} = 0$.
:::

Lý thuyết số dùng từ “không phân nhánh” cho điều kiện về $\mathfrak{m}_x$ và $\kappa(x)$, và đó là cùng một khái niệm.

::: example ex:smo-etale (Étale và phân nhánh)
1. *Trường.* Cho $K/k$ là hữu hạn và tách được, $K = k[x]/(g)$. Đạo hàm $g'$ là một phần tử khả nghịch trong $K$. Vậy $\operatorname{Spec} K \to \operatorname{Spec} k$ là étale.
2. *Các số nguyên Gauss.* Ta có $\mathbb{Z}[i] = \mathbb{Z}[x]/(x^2 + 1)$, và đạo hàm là $2i$. Vậy $\operatorname{Spec}\mathbb{Z}[i] \to \operatorname{Spec}\mathbb{Z}$ là étale bên ngoài điểm trên $2$. Trên $2$, iđêan tối đại là $(1 + i)$, và $2 = -i(1 + i)^2$. Vậy $\mathfrak{m}_x \neq 2\mathcal{O}$, và cấu xạ phân nhánh ở đó (@ex:smo-gaussian).
3. *Lũy thừa.* Cho $n \ge 1$ và $f : \mathbb{G}_{m, A} \to \mathbb{G}_{m, A}$, $x \mapsto x^n$. Nguồn là $A[t, 1/t][x]/(x^n - t)$, với đạo hàm $nx^{n - 1}$. Vậy $f$ là étale khi và chỉ khi $n$ là một phần tử khả nghịch trong $A$. Trên $\mathbb{A}^1_A$, cấu xạ phân nhánh dọc theo $x = 0$ với $n \ge 2$ và $A \neq 0$ (@fig:smo-etale).
:::

::: figure fig:smo-etale {fig=g13-smo-etale width=0.8}
Phủ kép $x \mapsto x^2 = t$ của đường thẳng, với các điểm thực khi $t > 0$. Trong (a), điểm $0$ bị bỏ đi, và phủ là étale. Trong (b), điểm này được trả lại. Hai tờ gặp nhau trên $t = 0$, và tiếp tuyến ở đó thẳng đứng.
:::

Một phép nhúng đóng là không phân nhánh, vì $\Omega = 0$. Nó chỉ là étale nếu nó cũng là một phép nhúng mở gần mỗi điểm (@exr:smo-open-diagonal). Vậy với các lược đồ trên một lược đồ cơ sở không phải là một trường, không phân nhánh yếu hơn étale.

## Các tọa độ étale

Một đa tạp trơn có các tọa độ địa phương. Trên một lược đồ trơn, ta có các hàm với tính chất này, nhưng ánh xạ mà chúng xác định là étale và không nhất thiết là đơn ánh.

::: theorem thm:smo-etale-local (Tọa độ étale) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f : X \to S$ là một cấu xạ và $x \in X$.

1. Cho $f$ trơn tại $x$ với số chiều tương đối $d$, và cho $g_1, \dots, g_d$ là các hàm trên một lân cận của $x$ sao cho $dg_1, \dots, dg_d$ là một cơ sở của $\Omega_{X/S} \otimes \kappa(x)$. Khi đó có một lân cận mở $U$ của $x$ mà trên đó $g = (g_1, \dots, g_d) : U \to \mathbb{A}^d_S$ là étale.
2. Cấu xạ $f$ trơn tại $x$ với số chiều tương đối $d$ khi và chỉ khi một lân cận $U$ của $x$ có một cấu xạ étale $U \to \mathbb{A}^d_S$ trên $S$.
:::

::: proof
1. Ta có thể lấy $S = \operatorname{Spec} A$ và $X = \operatorname{Spec} B$ với $B$ như trong @eq:smo-standard, $n - r = d$, và $g_i \in B$. Gọi $G_i \in A[x_1, \dots, x_n]$ là một phép nâng của $g_i$. Cấu xạ $g$ làm cho $B$ trở thành một đại số trên $A' = A[t_1, \dots, t_d]$, và
$$ B = A'[x_1, \dots, x_n]/(f_1, \dots, f_r,\ G_1 - t_1, \dots, G_d - t_d) . $$
Có $r + d = n$ phương trình với $n$ ẩn. Các hàng của ma trận Jacobi là các vectơ $df_1, \dots, df_r, dG_1, \dots, dG_d$. Trong $\kappa(x)^n$, các vectơ $df_i$ độc lập, và thương theo không gian mà chúng sinh ra là $\Omega_{X/S} \otimes \kappa(x)$. Các $dG_i$ cho một cơ sở của thương này. Vậy định thức khác $0$ tại $x$, và $g$ là étale gần $x$ theo @lem:smo-minor.
2. Cho $f$ trơn tại $x$. Trong số các $dx_i$ có một cơ sở của $\Omega_{X/S} \otimes \kappa(x)$, nên phần 1 áp dụng được cho các hàm tọa độ. Ngược lại, hợp thành của một cấu xạ étale với $\mathbb{A}^d_S \to S$ là trơn với số chiều tương đối $0 + d$, theo @prop:smo-permanence.
:::

Các hàm $g_i$ được gọi là các *tọa độ étale* tại $x$. Tại một điểm hữu tỉ $x$ của một lược đồ trơn trên một trường, ta có thể lấy các $g_i$ là một hệ tham số chính quy, vì khi đó $\mathfrak{m}_x/\mathfrak{m}_x^2 \to \Omega_{X/k} \otimes \kappa(x)$ là song ánh.

::: example ex:smo-cubic-coordinates (Tọa độ trên một đường cong bậc ba)
Cho $k$ có đặc số khác $2$, và cho $X$ là đường cong $y^2 = x^3 - x$. Quan hệ là $2y\,dy = (3x^2 - 1)\,dx$. Ở nơi $y \neq 0$, $dx$ là một cơ sở của $\Omega_{X/k}$, và $x$ là một tọa độ étale. Ở nơi $3x^2 - 1 \neq 0$, $y$ là một tọa độ étale. Dạng
$$ \omega = \frac{dx}{2y} = \frac{dy}{3x^2 - 1} $$
là một cơ sở của $\Omega_{X/k}$ trên cả hai tập, nên $\Omega_{X/k}$ là tự do hạng $1$. Ánh xạ étale $x$ không phải là đơn ánh: các điểm $(x, y)$ và $(x, -y)$ có cùng ảnh.
:::

::: check chk:smo-etale
1. Phép $x \mapsto x^3 - 3x$, xem như một cấu xạ $\mathbb{A}^1_{\mathbb{C}} \to \mathbb{A}^1_{\mathbb{C}}$, là étale ở đâu? Tìm ảnh của các điểm còn lại.
2. Cấu xạ $\operatorname{Spec}\mathbb{F}_p[x]/(x^p - x) \to \operatorname{Spec}\mathbb{F}_p$ có étale không? Còn $\mathbb{F}_p[x]/(x^p - 1)$ thì sao?
3. Tìm tất cả các số nguyên tố $p$ mà $x^2 - x + 5$ cho một cấu xạ étale trên $\mathbb{F}_p$.
4. Hãy cho các tọa độ étale trên $xy = 1$ và trên mặt phẳng bỏ đi gốc tọa độ, trên $k$.
:::
