---
title: "Phép trải rộng"
source: content/G13-schemes/05-properties-of-morphisms/07-mph-spreading.md
source_hash: "40f71f4e"
translator: agent
reviewed_by: ""
---

## Một phương trình trên hầu hết mọi số nguyên tố

Lấy phương trình $x^3 = 2$ và lược đồ $X = \operatorname{Spec}\mathbb{Z}[x]/(x^3 - 2)$ trên $\operatorname{Spec}\mathbb{Z}$. Thớ tổng quát là phổ của trường $\mathbb{Q}(\sqrt[3]{2})$. Trên một bao đóng đại số của $\mathbb{Q}$ nó trở thành ba điểm. Các thớ trên các số nguyên tố là gì?

Modulo $2$ ta có $x^3$, và modulo $3$ ta có $x^3 - 2 = (x + 1)^3$. Hai thớ này là các điểm bội ba. Với mọi số nguyên tố $p$ khác, đạo hàm $3x^2$ và $x^3 - 2$ không có không điểm chung. Vậy trên $\overline{\mathbb{F}_p}$ thớ trở thành ba điểm khác nhau, như trong thớ tổng quát. Cách ba điểm ấy được nhóm lại trên $\mathbb{F}_p$ thay đổi theo $p$ (@fig:mph-spreading).

::: figure fig:mph-spreading {fig=g13-mph-spreading width=0.95}
Các thớ của $x^3 = 2$ trên $\operatorname{Spec}\mathbb{Z}$. Các thớ trên $2$ và $3$ là các điểm bội ba. Trên mỗi số nguyên tố khác có ba điểm trên bao đóng đại số. Một khung chứa các điểm liên hợp với nhau, tức là một điểm của thớ. Thớ tổng quát ở bên phải quyết định bức tranh với mọi số nguyên tố trừ hữu hạn số.
:::

Với $x^n = 2$ và $n \ge 2$, các số nguyên tố xấu là các ước của $2n$. Nếu $p$ không là ước của $2n$ thì $nx^{n - 1}$ và $x^n - 2$ không có không điểm chung, và có $n$ điểm khác nhau trên $\overline{\mathbb{F}_p}$. Trên $2$, đa thức là $x^n$. Nếu $p$ là ước của $n$, với $n = pm$, thì modulo $p$ nó là $(x^m - 2)^p$. Vậy các số nguyên tố tốt là các điểm đóng của tập mở $\operatorname{Spec}\mathbb{Z}[1/2n]$.

Một phát biểu về thớ tổng quát dùng hữu hạn đa thức thì đúng sau khi ta làm cho hữu hạn mẫu số khả nghịch. Phương pháp chứng minh này, và mỗi kết quả thuộc loại này, được gọi là **phép trải rộng**.

## Định lý

Cho $S$ là một lược đồ nguyên với điểm tổng quát $\eta$ và trường hàm $K = \kappa(\eta)$. Với một $S$-lược đồ $X$ và một tập mở $V \subseteq S$, gọi $X_V$ là nghịch ảnh của $V$. Với một $S$-cấu xạ $f : X \to Y$ ta viết $f_\eta : X_\eta \to Y_\eta$ và $f_V : X_V \to Y_V$.

::: proposition prop:mph-spreading (Phép trải rộng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $S$ là một lược đồ Noether nguyên, cho $X$ và $Y$ là các lược đồ kiểu hữu hạn trên $S$, và cho $f : X \to Y$ là một $S$-cấu xạ. Nếu $f_\eta$ có một trong các tính chất sau thì có một tập mở khác rỗng $V \subseteq S$ sao cho $f_V$ có cùng tính chất đó:

1. toàn ánh;
2. hữu hạn;
3. là một đẳng cấu.
:::

::: proof
Ta có thể thay $S$ bằng một tập mở afin khác rỗng $\operatorname{Spec} A$. Khi đó $A$ là một miền nguyên Noether với trường các thương $K$. “Thu nhỏ $S$” có nghĩa là thay $A$ bằng $A_a$ với một phần tử khác không $a \in A$. Ta có thể làm điều này hữu hạn lần. Mọi lược đồ ở đây đều là Noether, và $f$ có kiểu hữu hạn.

*Một nhận xét cho cả ba phần.* Cho $q : Y \to S$ là cấu xạ cấu trúc và $C \subseteq Y$ là một tập xây dựng được không chứa điểm nào của $Y_\eta$. Theo @thm:mph-chevalley tập $q(C)$ là xây dựng được, và nó không chứa $\eta$. Phần bù của $q(C)$ là xây dựng được và chứa $\eta$, nên nó chứa một tập mở khác rỗng $V$, như trong chứng minh của @cor:mph-generic-image. Sau khi ta thu nhỏ $S$, tập $C$ là rỗng.

*Toàn ánh.* Tập $f(X)$ là xây dựng được trong $Y$. Phần bù $C$ của nó không chứa điểm nào của $Y_\eta$, vì $f_\eta$ là toàn ánh. Theo nhận xét, $C$ trở thành rỗng.

*Hữu hạn.* Lược đồ $Y$ là một hợp hữu hạn của các tập mở afin $Y_j$. Chỉ cần xét từng $Y_j$ rồi lấy giao của các tập $V$. Vậy cho $Y = \operatorname{Spec} C$. Khi đó $X_\eta$ là afin, vì $f_\eta$ là hữu hạn.

Trước hết ta chứng tỏ rằng $X$ trở thành afin. Cho $R = \Gamma(X, \mathcal{O}_X)$, và cho $X$ là hợp của các tập mở afin $U_1, \dots, U_r$. Vành $R$ là hạt nhân của một đồng cấu từ $\prod_i \mathcal{O}_X(U_i)$ đến một tích hữu hạn của các vành $\mathcal{O}_X(U_{ijk})$, trong đó các $U_{ijk}$ là hữu hạn tập mở afin phủ $U_i \cap U_j$. Phép địa phương hóa là khớp, nên $\Gamma(X_\eta, \mathcal{O}_{X_\eta}) = R \otimes_A K$. Cũng như vậy, $\Gamma(X_a, \mathcal{O}_X) = R_a$ với một phần tử khác không $a \in A$. Lược đồ afin $X_\eta$ được phủ bởi hữu hạn tập mở cơ bản $(X_\eta)_{h_1}, \dots, (X_\eta)_{h_m}$ của nó, mỗi tập nằm trong một $(U_i)_\eta$ nào đó. Vậy có các $g_j \in R \otimes_A K$ với $\sum_j g_jh_j = 1$. Ta thu nhỏ $S$ sao cho mọi $g_j$ và $h_j$ đến từ $R$ và phương trình đúng trong $R$. Với mỗi $j$, tập $X_{h_j} \setminus U_{i(j)}$ là đóng địa phương, và nó không chứa điểm nào của $X_\eta$. Theo nhận xét, với $X$ thay cho $Y$, ta có thể thu nhỏ $S$ sao cho $X_{h_j} \subseteq U_{i(j)}$ với mọi $j$. Khi đó $X_{h_j}$ là một tập mở cơ bản của lược đồ afin $U_{i(j)}$, nên nó là afin. Theo @thm:schm-affine-criterion, $X$ là afin.

Cho $X = \operatorname{Spec} B$, với $B$ được sinh bởi $b_1, \dots, b_m$ trên $C$. Trong $B \otimes_A K$, mỗi $b_j$ thỏa mãn một phương trình monic với hệ số trong $C \otimes_A K$. Ta thu nhỏ $S$ sao cho các hệ số đến từ $C$ và các phương trình đúng trong $B$. Khi đó $B$ hữu hạn trên $C$.

*Đẳng cấu.* Theo phần thứ hai, ta thu nhỏ $S$ sao cho $f$ là hữu hạn. Ta lại cho $Y = \operatorname{Spec} C$ và $X = \operatorname{Spec} B$, với $B$ hữu hạn trên $C$. Hạt nhân $I$ và đối hạt nhân $M$ của $C \to B$ là các $C$-môđun hữu hạn sinh, vì $C$ là Noether. Theo giả thiết $I \otimes_A K = 0$ và $M \otimes_A K = 0$. Vậy mỗi phần tử trong hữu hạn phần tử sinh bị triệt tiêu bởi một phần tử khác không của $A$. Tích $a$ của các phần tử này triệt tiêu $I$ và $M$. Sau khi ta thu nhỏ $S$ thành $D(a)$, đồng cấu $C \to B$ là một đẳng cấu.
:::

Tập mở $V$ không rỗng, nên với $S = \operatorname{Spec}\mathbb{Z}$ nó chứa mọi số nguyên tố trừ hữu hạn số.

::: pitfall pit:mph-spreading (Cần kiểu hữu hạn)
Cho $S = Y = \operatorname{Spec}\mathbb{Z}$ và $X = \operatorname{Spec}\mathbb{Q}$. Khi đó $f_\eta$ là một đẳng cấu, nhưng $f_V$ không là toàn ánh với bất kỳ tập mở khác rỗng $V$ nào.
:::

Về trình bày hữu hạn thay cho điều kiện Noether, và về một danh sách các tính chất khác, xem [@grothendieck1966, Theorem 8.10.5]. Cùng phương pháp đó cho thấy rằng một lược đồ kiểu hữu hạn trên một trường đến từ một lược đồ trên một vành hữu hạn sinh trên $\mathbb{Z}$. Trong @exr:mph-ax bạn dùng điều này để chứng minh một định lý về các đa tạp phức bằng các trường hữu hạn.

::: check chk:mph-spreading
1. Tìm các số nguyên tố xấu của $x^2 = 5$. So sánh với bảng trong @ex:mph-root-five.
2. Cho $f : \operatorname{Spec}\mathbb{Z}[x]/(3x - 1) \to \operatorname{Spec}\mathbb{Z}$. Chứng tỏ rằng $f_\eta$ là một đẳng cấu. Tìm $V$ lớn nhất mà $f_V$ là một đẳng cấu.
3. Cho $\mathbb{Z}$-cấu xạ $\operatorname{Spec}\mathbb{Z}[x, y]/(xy - 6) \to \mathbb{A}^1_{\mathbb{Z}}$ là phép chiếu lên $x$. Trên những số nguyên tố nào thì mọi thớ của nó đều hữu hạn?
4. Cho $X$ có kiểu hữu hạn trên $\mathbb{Z}$ với $X_\eta = \varnothing$. Chứng tỏ rằng $X$ có kiểu hữu hạn trên $\mathbb{Z}/m$ với một $m \ge 1$ nào đó, hoặc nêu một phản ví dụ.
:::
