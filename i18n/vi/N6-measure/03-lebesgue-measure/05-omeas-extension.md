---
title: Mở rộng một tiền độ đo
source: content/N6-measure/03-lebesgue-measure/05-omeas-extension.md
source_hash: "3e954e32"
translator: agent
reviewed_by: ""
---

Độ đo Lebesgue đến từ một công thức: biết kích thước của các tập đơn giản, phủ các tập khác bằng các tập đơn giản, rồi áp dụng phép thử của Carathéodory. Mục này chỉ ra rằng công thức ấy chạy được mỗi khi kích thước của các tập đơn giản cộng tính đếm được, và cho biết khi nào độ đo nó tạo ra là duy nhất.

Trên đường thẳng, các tập đơn giản là các hợp hữu hạn của các khoảng nửa mở, chúng ghép với nhau mà không chồng lên nhau: $(0, 1] \cup (1, 2] = (0, 2]$. Cho $\mathcal{A}$ là họ các hợp rời hữu hạn của các khoảng $(a, b]$ với $-\infty \le a < b \le \infty$, trong đó $(a, \infty]$ nghĩa là $(a, \infty)$, cùng với $\varnothing$. Giao của hai khoảng như vậy là một khoảng như vậy hoặc rỗng, và phần bù của một khoảng là hợp của nhiều nhất hai khoảng. Vậy $\mathcal{A}$ là một đại số tập hợp theo nghĩa của Chương 2. Nó không phải là một $\sigma$-đại số, vì hợp của các khoảng $(\frac{1}{2n+1}, \frac{1}{2n}]$ không thuộc $\mathcal{A}$.

## Tiền độ đo

::: definition def:omeas-premeasure (Tiền độ đo)
Cho $\mathcal{A}$ là một đại số các tập con của $X$. Một **tiền độ đo** trên $\mathcal{A}$ là một hàm $\mu_0 : \mathcal{A} \to [0, \infty]$ với $\mu_0(\varnothing) = 0$ sao cho
$$ \mu_0\Big(\bigcup_{j=1}^{\infty} A_j\Big) = \sum_{j=1}^{\infty} \mu_0(A_j) $$ {#eq:omeas-premeasure}
mỗi khi $A_1, A_2, \dots \in \mathcal{A}$ đôi một rời nhau và hợp của chúng thuộc $\mathcal{A}$. Nó là $\sigma$-hữu hạn nếu $X = \bigcup_k X_k$ với các tập $X_k \in \mathcal{A}$ có $\mu_0(X_k) < \infty$.
:::

Một tiền độ đo thì cộng tính hữu hạn (lấy $A_j = \varnothing$ với $j$ lớn), nên nó đơn điệu trên $\mathcal{A}$.

::: example ex:omeas-not-premeasure
Trên $X = \mathbb{N}$, cho $\mathcal{A}$ gồm các tập hữu hạn và các tập có phần bù hữu hạn. Đây là một đại số tập hợp. Đặt $\mu_0(A) = 0$ với $A$ hữu hạn và $\mu_0(A) = 1$ với $A$ có phần bù hữu hạn. Hai tập rời nhau không thể cùng có phần bù hữu hạn, nên $\mu_0$ cộng tính hữu hạn. Nhưng $\mathbb{N} = \bigcup_n \{n\}$ cho $1 = \mu_0(\mathbb{N}) \ne \sum_n \mu_0(\{n\}) = 0$. Vậy $\mu_0$ không phải là một tiền độ đo, và không có độ đo nào trên các tập con của $\mathbb{N}$ mở rộng nó.
:::

::: example ex:omeas-length-premeasure
Với $A \in \mathcal{A}$ là một hợp rời của các khoảng $(a_i, b_i]$, đặt $\mu_0(A) = \sum_i (b_i - a_i)$. Khi đó $\mu_0(A) = m(A)$, nên $\mu_0$ là một tiền độ đo, $\sigma$-hữu hạn với $X_k = (-k, k]$. Nếu chưa có độ đo Lebesgue trong tay, điều này cần lập luận compact của @thm:omeas-interval, và @sec:omeas-stieltjes đưa ra lập luận đó cho mọi hàm tăng liên tục phải.
:::

## Định lý mở rộng

Cho một tiền độ đo $\mu_0$ trên $\mathcal{A}$, ta phủ các tập bằng các tập của $\mathcal{A}$, như trong @eq:omeas-outer-from-cover:
$$ \mu^*(E) = \inf \Big\{ \sum_k \mu_0(A_k) : A_k \in \mathcal{A}, \ E \subseteq \bigcup_k A_k \Big\}. $$ {#eq:omeas-induced-outer}
Theo @prop:omeas-outer-from-cover đây là một độ đo ngoài, gọi là độ đo ngoài cảm sinh bởi $\mu_0$. Với độ dài, nó chính là $m^*$: khoảng $(a, b]$ nằm trong $(a, b + \varepsilon)$, và $(a, b)$ là hợp rời của các khoảng $(a + \frac{b - a}{k + 1}, a + \frac{b - a}{k}]$ có cùng tổng độ dài.

::: theorem thm:omeas-extension (Mở rộng một tiền độ đo)
Cho $\mu_0$ là một tiền độ đo trên một đại số $\mathcal{A}$ các tập con của $X$, và cho $\mu^*$ là độ đo ngoài cảm sinh bởi $\mu_0$.

1. $\mu^*(A) = \mu_0(A)$ với mọi $A \in \mathcal{A}$.
2. Mọi tập của $\mathcal{A}$ đều $\mu^*$-đo được. Vậy thu hẹp $\mu$ của $\mu^*$ lên $\sigma$-đại số $\sigma(\mathcal{A})$ sinh bởi $\mathcal{A}$ là một độ đo mở rộng $\mu_0$.
3. Nếu $\nu$ là một độ đo trên $\sigma(\mathcal{A})$ mở rộng $\mu_0$ thì $\nu(E) \le \mu(E)$ với mọi $E \in \sigma(\mathcal{A})$, và dấu bằng xảy ra khi $\mu(E) < \infty$. Nếu $\mu_0$ là $\sigma$-hữu hạn thì $\nu = \mu$.
:::

::: proof
*Phần 1.* Tập $A$ tự phủ chính nó, nên $\mu^*(A) \le \mu_0(A)$. Với bất đẳng thức kia, cho $A \subseteq \bigcup_k A_k$ với $A_k \in \mathcal{A}$. Các tập $B_k = A \cap A_k \setminus (A_1 \cup \dots \cup A_{k-1})$ thuộc $\mathcal{A}$, đôi một rời nhau, nằm trong $A_k$, và hợp của chúng là $A$. Ở đây ta dùng việc $\mu_0$ là một tiền độ đo:
$$ \mu_0(A) = \sum_k \mu_0(B_k) \le \sum_k \mu_0(A_k). $$
Lấy cận dưới đúng trên các phủ ta được $\mu_0(A) \le \mu^*(A)$.

*Phần 2.* Như trong @lem:omeas-half-line, cho $A \in \mathcal{A}$, cho $\mu^*(E) < \infty$, và lấy một phủ $A_k \in \mathcal{A}$ của $E$ với $\sum_k \mu_0(A_k) \le \mu^*(E) + \varepsilon$. Các tập $A_k \cap A$ phủ $E \cap A$, các tập $A_k \setminus A$ phủ $E \setminus A$, và $\mu_0(A_k) = \mu_0(A_k \cap A) + \mu_0(A_k \setminus A)$. Do đó
$$ \mu^*(E \cap A) + \mu^*(E \setminus A) \le \sum_k \mu_0(A_k \cap A) + \sum_k \mu_0(A_k \setminus A) \le \mu^*(E) + \varepsilon. $$
Vậy $\mathcal{A} \subseteq \mathcal{M}_{\mu^*}$. Theo @thm:omeas-caratheodory, $\mathcal{M}_{\mu^*}$ là một $\sigma$-đại số, nên nó chứa $\sigma(\mathcal{A})$, và $\mu^*$ là một độ đo trên nó. Cùng với phần 1, $\mu$ mở rộng $\mu_0$.

*Phần 3.* Cho $E \in \sigma(\mathcal{A})$ và cho các $A_k \in \mathcal{A}$ phủ $E$. Khi đó $\nu(E) \le \sum_k \nu(A_k) = \sum_k \mu_0(A_k)$, và lấy cận dưới đúng trên các phủ ta được $\nu(E) \le \mu(E)$.

Bây giờ cho $\mu(E) < \infty$ và $\varepsilon > 0$. Lấy một phủ với $\sum_k \mu_0(A_k) < \mu(E) + \varepsilon$ và đặt $B = \bigcup_k A_k$. Các hợp hữu hạn $A_1 \cup \dots \cup A_n$ nằm trong $\mathcal{A}$, nơi $\nu$ và $\mu$ trùng nhau, và chúng tăng tới $B$; theo tính liên tục từ dưới, $\nu(B) = \mu(B)$. Ngoài ra $\mu(B) \le \sum_k \mu_0(A_k) < \mu(E) + \varepsilon$, nên $\mu(B \setminus E) < \varepsilon$, và theo phần đầu $\nu(B \setminus E) \le \mu(B \setminus E) < \varepsilon$. Do đó
$$ \mu(E) \le \mu(B) = \nu(B) = \nu(E) + \nu(B \setminus E) < \nu(E) + \varepsilon. $$
Vậy $\mu(E) \le \nu(E)$, và hai giá trị bằng nhau.

Nếu $\mu_0$ là $\sigma$-hữu hạn, ta có thể lấy các $X_k$ đôi một rời nhau (thay $X_k$ bởi $X_k \setminus (X_1 \cup \dots \cup X_{k-1})$). Với mọi $E \in \sigma(\mathcal{A})$ các tập $E \cap X_k$ có độ đo hữu hạn, nên
$$ \nu(E) = \sum_k \nu(E \cap X_k) = \sum_k \mu(E \cap X_k) = \mu(E). $$
:::

Định lý này thường được gọi theo tên Carathéodory và Hahn. Định lý $\pi$-$\lambda$ cho một con đường thứ hai tới tính duy nhất (@thm:salg-uniqueness, @cor:salg-line).

::: corollary cor:omeas-length-unique
Độ đo Lebesgue là độ đo duy nhất $\nu$ trên các tập Borel của $\mathbb{R}$ với $\nu((a, b]) = b - a$ với mọi $a < b$.
:::

::: proof
Một $\nu$ như vậy gán cho mỗi tập của $\mathcal{A}$ độ đo $\mu_0$ của @ex:omeas-length-premeasure, nhờ tính cộng tính hữu hạn và, với các khoảng không bị chặn, tính liên tục từ dưới. Đại số $\mathcal{A}$ sinh ra các tập Borel, vì mọi khoảng mở là một hợp đếm được của các tập $(a, b]$, và $\mu_0$ là $\sigma$-hữu hạn. Vậy $\nu = m$ trên các tập Borel theo @thm:omeas-extension.
:::

## Khi tính duy nhất không còn

::: example ex:omeas-not-unique
Cho $X = \mathbb{Q}$, cho $\mathcal{A}$ là các hợp rời hữu hạn của các tập $(a, b] \cap \mathbb{Q}$, và đặt $\mu_0(A) = \infty$ với mọi $A \in \mathcal{A}$ khác rỗng. Đây là một tiền độ đo không $\sigma$-hữu hạn. Vì $\{q\} = \bigcap_n (q - \frac1n, q] \cap \mathbb{Q}$, $\sigma(\mathcal{A})$ chứa mọi tập con của $\mathbb{Q}$. Độ đo đếm và hai lần độ đo đếm đều mở rộng $\mu_0$, vì mỗi tập khác rỗng của $\mathcal{A}$ là vô hạn. Vậy phần 3 cần tính $\sigma$-hữu hạn.
:::

Độ đo $\mu$ được định nghĩa trên toàn bộ $\mathcal{M}_{\mu^*}$, họ này có thể lớn hơn $\sigma(\mathcal{A})$: với độ dài nó là $\mathcal{L}$. Với một tiền độ đo $\sigma$-hữu hạn, các tập thêm vào sai khác các tập của $\sigma(\mathcal{A})$ bởi các tập không, như trong @cor:omeas-borel-modulo-null (@exr:omeas-completion).

::: check chk:omeas-extension
1. Họ các hợp hữu hạn của các khoảng mở của $\mathbb{R}$ có phải là một đại số tập hợp không?
2. Trong phần 1 của chứng minh, vì sao ta không thể viết $\mu_0(A) \le \sum_k \mu_0(A_k)$ mà không cần các tập $B_k$?
3. Trên $X = \{1, 2, 3\}$ cho $\mathcal{A} = \{\varnothing, \{1\}, \{2, 3\}, X\}$ và $\mu_0(\{1\}) = 1$, $\mu_0(\{2, 3\}) = 2$. Mô tả mọi độ đo trên các tập con của $X$ mở rộng $\mu_0$, và độ đo $\mu$ của @thm:omeas-extension.
:::
