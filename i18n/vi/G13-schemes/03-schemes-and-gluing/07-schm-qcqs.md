---
title: "Các hàm có một mẫu số"
source: content/G13-schemes/03-schemes-and-gluing/07-schm-qcqs.md
source_hash: "8764fdd1"
translator: agent
reviewed_by: ""
---

## Hai điều kiện hữu hạn

Trên một lược đồ afin $\operatorname{Spec} A$, các hàm trên $D(f)$ là các phân thức $a/f^n$. Trên một lược đồ tổng quát, một hàm trên $X_f$ có một mẫu số trên mỗi mảnh afin. Để tìm một mẫu số cho mọi mảnh, ta cần hữu hạn mảnh, và hữu hạn mảnh trong các phần giao.

::: definition def:schm-qcqs (Tựa compact và tựa tách)
Một lược đồ $X$ là *tựa compact* nếu mọi phủ mở của $X$ đều có một phủ con hữu hạn. Nó là một **lược đồ tựa tách** nếu giao của hai tập con mở tựa compact bất kỳ của $X$ là tựa compact.
:::

::: lean def:schm-qcqs
:::

Một lược đồ là tựa compact khi và chỉ khi nó là một hợp hữu hạn của các tập mở afin (@exr:schm-quasi-compact). Một lược đồ afin là tựa tách: một tập mở tựa compact của $\operatorname{Spec} A$ là một hợp hữu hạn của các tập mở cơ bản $D(f)$, và $D(f) \cap D(g) = D(fg)$. Với các lược đồ khác, một phủ hữu hạn là đủ để kiểm tra.

::: lemma lem:schm-qs-test (Kiểm tra trên một phủ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X = U_1 \cup \dots \cup U_r$ là một phủ hữu hạn bằng các tập mở afin sao cho $U_i \cap U_j$ là tựa compact với mọi $i, j$. Khi đó $X$ là tựa compact và tựa tách.
:::

::: proof
Lược đồ $X$ là một hợp hữu hạn của các tập tựa compact, nên nó là tựa compact. Cho $V$ là một tập mở tựa compact. Nó là một hợp hữu hạn của các tập $W$, mỗi tập là một tập mở cơ bản trong một $U_i$ nào đó. Tập $U_i \cap U_j$ là tựa compact và mở trong lược đồ afin $U_i$. Vậy $W \cap U_j = W \cap (U_i \cap U_j)$ là giao của hai tập mở tựa compact của $U_i$, và nó là tựa compact. Do đó $V \cap U_j$ là tựa compact với mỗi $j$.

Cho $V'$ là một tập mở tựa compact thứ hai. Khi đó $V \cap V'$ là hợp của $r$ tập $(V \cap U_j) \cap (V' \cap U_j)$. Mỗi tập là giao của hai tập mở tựa compact của lược đồ afin $U_j$, nên nó là tựa compact.
:::

Mọi lược đồ Noether địa phương đều tựa tách (@exr:schm-noetherian-qs). Các không gian $\mathbb{P}^n_A$ là tựa compact và tựa tách với mọi vành $A$, vì các mảnh của chúng giao nhau theo các tập mở afin. Một lược đồ không tựa tách phải có một mảnh afin mà vành của nó không phải là Noether, như trong @exr:schm-two-origins-plane.

## Một mẫu số cho mọi mảnh

::: lemma lem:schm-qcqs (Các hàm trên tập mở mà ở đó f khả nghịch)
Cho $X$ là một lược đồ và $f \in \Gamma(X, \mathcal{O}_X)$.

1. Cho $X$ là tựa compact, và cho $a \in \Gamma(X, \mathcal{O}_X)$ với $a|_{X_f} = 0$. Khi đó $f^na = 0$ với một $n \ge 0$ nào đó.
2. Cho $X$ là tựa compact và tựa tách, và cho $b \in \mathcal{O}_X(X_f)$. Khi đó có $n \ge 0$ và $c \in \Gamma(X, \mathcal{O}_X)$ với $c|_{X_f} = f^nb$.

Vậy với một lược đồ tựa compact và tựa tách $X$, đồng cấu
$$ \Gamma(X, \mathcal{O}_X)_f \to \mathcal{O}_X(X_f) , \qquad a/f^n \mapsto a|_{X_f} \, f^{-n} $$ {#eq:schm-qcqs}
là một đẳng cấu.
:::

::: proof
Cho $X = U_1 \cup \dots \cup U_r$ với các tập mở afin $U_i$. Tập $U_i \cap X_f$ là tập mở cơ bản của $f|_{U_i}$ trong $U_i$, nên $\mathcal{O}_X(U_i \cap X_f) = \mathcal{O}_X(U_i)_f$.

1. Thu hẹp của $a$ lên $U_i$ là $0$ trong $\mathcal{O}_X(U_i)_f$. Vậy $f^{n_i}a = 0$ trên $U_i$ với một $n_i$ nào đó. Lấy $n$ là số lớn nhất trong các $n_i$. Khi đó $f^na = 0$ trên mọi $U_i$, nên $f^na = 0$.
2. Trên $U_i \cap X_f$ ta có $b = c_i/f^m$ với $c_i \in \mathcal{O}_X(U_i)$. Ta lấy cùng một $m$ cho mọi $i$. Trên $U_i \cap U_j \cap X_f$ cả $c_i$ và $c_j$ đều bằng $f^mb$, nên $c_i - c_j$ là $0$ ở đó. Lược đồ $U_i \cap U_j$ là tựa compact, vì $X$ là tựa tách. Theo phần 1 cho lược đồ này, $f^s(c_i - c_j) = 0$ trên $U_i \cap U_j$ với một $s$ nào đó, và ta lấy cùng một $s$ cho mọi cặp. Vậy các hàm $f^sc_i$ trùng nhau trên các phần giao và dán thành một hàm $c \in \Gamma(X, \mathcal{O}_X)$. Trên $X_f$ nó là $f^{s+m}b$.

Trong @eq:schm-qcqs, tính đơn ánh là phần 1: nếu $a|_{X_f}f^{-n} = 0$ thì $f^ra = 0$ với một $r$ nào đó, và $a/f^n = 0$. Tính toàn ánh là phần 2.
:::

::: lean lem:schm-qcqs
:::

Không thể bỏ tính tựa compact (@exr:schm-no-qc).

## Khi nào một lược đồ là afin?

Ánh xạ chính tắc $u_X : X \to \operatorname{Spec}\Gamma(X, \mathcal{O}_X)$ quyết định $X$ có phải là afin hay không (@cor:aff-canonical-map), nhưng nó có thể khó tính. Tiêu chuẩn tiếp theo chỉ đòi hỏi một vài hàm.

::: theorem thm:schm-affine-criterion (Một tiêu chuẩn cho lược đồ afin)
Cho $X$ là một lược đồ và $A = \Gamma(X, \mathcal{O}_X)$. Khi đó $X$ là afin khi và chỉ khi có hữu hạn phần tử $f_1, \dots, f_n \in A$ sinh ra iđêan $A$ sao cho mọi tập mở $X_{f_i}$ đều là afin.
:::

::: proof
Nếu $X$ là afin, lấy $n = 1$ và $f_1 = 1$.

Ngược lại, cho trước các $f_i$ như vậy. *Chúng cho một phủ.* Viết $1 = \sum_i c_if_i$ trong $A$. Nếu một điểm $x$ không nằm trong $X_{f_i}$ nào thì $1 = \sum_i c_i(x)f_i(x) = 0$ trong trường $\kappa(x)$. Điều này không thể xảy ra. Vậy $X = X_{f_1} \cup \dots \cup X_{f_n}$.

*Lược đồ $X$ là tựa compact và tựa tách.* Tập $X_{f_i} \cap X_{f_j}$ là tập mở cơ bản của $f_j|_{X_{f_i}}$ trong lược đồ afin $X_{f_i}$. Vậy nó là afin, và nó là tựa compact. Bây giờ dùng @lem:schm-qs-test.

*Ánh xạ chính tắc là một đẳng cấu.* Theo @eq:aff-preimage ta có $u_X^{-1}(D(f_i)) = X_{f_i}$. Thu hẹp $X_{f_i} \to D(f_i) = \operatorname{Spec} A_{f_i}$ là một cấu xạ giữa các lược đồ afin, và nó ứng với đồng cấu $A_{f_i} \to \mathcal{O}_X(X_{f_i})$. Theo @lem:schm-qcqs đây là một đẳng cấu vành, nên $X_{f_i} \to D(f_i)$ là một đẳng cấu (@cor:aff-duality). Các tập $D(f_i)$ phủ $\operatorname{Spec} A$, vì các $f_i$ sinh ra $A$. Vậy $u_X$ là một đẳng cấu.
:::

::: lean thm:schm-affine-criterion
:::

Điều kiện các $f_i$ sinh ra $A$ là cần thiết. Trong mặt phẳng bỏ đi gốc tọa độ $U$, các hàm $x$ và $y$ có các tập afin $U_x$ và $U_y$ phủ $U$. Nhưng $x$ và $y$ không sinh ra $k[x, y]$, và $U$ không phải là afin.

::: example ex:schm-product-of-fields (Vô hạn điểm so với một vành)
Cho $X = \bigsqcup_p \operatorname{Spec}\mathbb{F}_p$ lấy trên mọi số nguyên tố $p$. Các điểm của nó là các số nguyên tố, với tôpô rời rạc. Một hàm trên $X$ là một họ các giá trị, nên $B = \Gamma(X, \mathcal{O}_X) = \prod_p \mathbb{F}_p$. Không gian $X$ không tựa compact, nên $X$ không phải là afin, và $\operatorname{Spec} B$ là một lược đồ khác.

Gọi $e_p \in B$ là phần tử có thành phần $1$ tại $p$ và $0$ tại mọi chỗ khác. Ảnh của điểm $p$ trong $\operatorname{Spec} B$ là hạt nhân của phép chiếu $B \to \mathbb{F}_p$, và $e_p$ không nằm trong hạt nhân đó. Các họ chỉ có hữu hạn thành phần khác không lập thành một iđêan $I \ne B$. Cho $\mathfrak{m}$ là một iđêan tối đại với $I \subseteq \mathfrak{m}$. Nó chứa mọi $e_p$, nên nó không nằm trong ảnh của $X$. Vậy $\operatorname{Spec} B$ có nhiều điểm hơn $X$.

Đặc số của $B/\mathfrak{m}$ là bao nhiêu? Với một số nguyên tố $p$, phần tử $p + e_p$ không có thành phần nào là $0$: tại $p$ nó là $1$, và tại $q \ne p$ nó là $p \ne 0$ trong $\mathbb{F}_q$. Vậy nó là một phần tử khả nghịch. Vì $e_p \in \mathfrak{m}$, số $p$ không thuộc $\mathfrak{m}$. Điều này đúng với mọi $p$, nên $B/\mathfrak{m}$ là một trường có đặc số $0$, được tạo ra từ các trường hữu hạn.
:::

::: check chk:schm-qcqs
1. Cho $X = \mathbb{P}^1_A$. Các tập mở $X_f$ với $f \in \Gamma(X, \mathcal{O}_X)$ là những tập nào?
2. Cho $X$ là đường thẳng có hai gốc trên $k$ và $f = t$. Tính cả hai vế của @eq:schm-qcqs.
3. Chứng minh phần 2 của @lem:schm-qcqs dùng việc $X$ là tựa tách ở chỗ nào?
4. Hợp của hai tập mở afin $D(x)$ và $D(y - 1)$ trong $\operatorname{Spec} k[x, y]$ có phải là afin không?
:::
