---
title: Bổ đề Nakayama
source: content/A6-modules/12-jacobson-radical/03-jrad-nakayama.md
source_hash: "f35c79ec"
translator: agent
reviewed_by: ""
---

## Bổ đề

Với một iđêan hai phía $I$ và một môđun trái $M$, tập $IM$ gồm các tổng hữu hạn $\sum a_i m_i$ với $a_i \in I$ là một môđun con (@sec:lmod-carry-over).

::: theorem thm:jrad-nakayama (Bổ đề Nakayama)
Cho $M$ là một $R$-môđun trái hữu hạn sinh, và $J = J(R)$.

1. Nếu $JM = M$, thì $M = 0$.
2. Nếu $N$ là một môđun con với $N + JM = M$, thì $N = M$.
:::

::: proof
1. Giả sử $M \neq 0$, và lấy các phần tử sinh $m_1, \dots, m_n$ với $n \geq 1$ nhỏ nhất có thể. Vì $m_1 \in JM$, và mỗi phần tử của $JM$ là một tổng $\sum a_k y_k$ với $a_k \in J$ và $y_k$ là một tổ hợp của các $m_i$, ta được $m_1 = r_1 m_1 + \dots + r_n m_n$ với mọi $r_i \in J$, vì $J$ là hai phía (@thm:jrad-characterizations). Vậy $(1 - r_1) m_1 = r_2 m_2 + \dots + r_n m_n$. Theo @thm:jrad-characterizations, $1 - r_1$ là một phần tử khả nghịch. Vậy $m_1$ là một tổ hợp của $m_2, \dots, m_n$, và $n - 1$ phần tử này sinh ra $M$. Điều này mâu thuẫn với cách chọn $n$.

2. Thương $M/N$ là hữu hạn sinh, và $J(M/N) = (JM + N)/N = M/N$. Theo 1, $M/N = 0$.
:::

::: lean thm:jrad-nakayama
:::

Đây là **bổ đề Nakayama**. Chứng minh mở rộng @exr:proj-kaplansky từ các vành giao hoán địa phương sang mọi vành.

Bổ đề cần tính hữu hạn sinh. Cho $R = \mathbb{Z}_{(p)}$, các phân số $a/b$ với $p \nmid b$. Căn của nó là $p\mathbb{Z}_{(p)}$, vì $R$ là địa phương. Môđun $M = \mathbb{Q}$ có $pM = M$, vì $x = p \cdot (x/p)$, nên $J(R)M = M$ và $M \neq 0$. Ở đây $\mathbb{Q}$ không hữu hạn sinh trên $\mathbb{Z}_{(p)}$. Với hữu hạn phân số, có một $e$ sao cho $p^e$ nhân với mỗi phân số đó không còn $p$ ở mẫu số. Điều này cũng đúng cho các tổ hợp của chúng, và do đó $1/p^{e+1}$ không phải là một tổ hợp như vậy.

## Nâng các phần tử sinh

::: corollary cor:jrad-lift-generators (Các phần tử sinh modulo căn)
Cho $M$ là hữu hạn sinh, và cho $m_1, \dots, m_n \in M$ có ảnh sinh ra $M/J(R)M$. Khi đó $m_1, \dots, m_n$ sinh ra $M$.
:::

::: proof
Đặt $N = Rm_1 + \dots + Rm_n$. Mỗi $m \in M$ bằng $\sum r_i m_i$ modulo $J(R)M$, nên $N + J(R)M = M$. Theo @thm:jrad-nakayama, $N = M$.
:::

::: lean cor:jrad-lift-generators
:::

Lấy $R = \mathbb{Z}/4$, với $J(R) = (2)$, và $M = R^2$ (@fig:jrad-nakayama). Khi đó $JM = 2M$ có $4$ phần tử, và $M/JM \cong (\mathbb{Z}/2)^2$. Các phần tử $u = (1, 2)$ và $v = (2, 3)$ có ảnh là $(1, 0)$ và $(0, 1)$, hai phần tử sinh ra $(\mathbb{Z}/2)^2$. Vậy $u$ và $v$ sinh ra $M$. Thật vậy, ma trận có các cột $u$ và $v$ có định thức $3 - 4 = -1$, một phần tử khả nghịch của $\mathbb{Z}/4$. Iđêan phải nằm trong căn. Với $M = \mathbb{Z}$, ảnh của $3$ sinh ra $M/5M$, nhưng $3$ không sinh ra $\mathbb{Z}$. Ở đây $5\mathbb{Z} \not\subseteq J(\mathbb{Z}) = 0$.

::: figure fig:jrad-nakayama {fig=a6-jrad-nakayama width=0.85}
Trái: $16$ phần tử của $M = (\mathbb{Z}/4)^2$, với $4$ phần tử của $JM = 2M$ tô màu nhấn. Phải: thương $M/JM \cong (\mathbb{Z}/2)^2$. Các phần tử $u = (1, 2)$ và $v = (2, 3)$ có ảnh là cơ sở $(1, 0)$ và $(0, 1)$ của thương, nên chúng sinh ra $M$.
:::

## Các tập sinh tối tiểu trên một vành địa phương

Một tập sinh của $M$ là tối tiểu khi không có tập con thực sự nào sinh ra $M$. Trên $\mathbb{Z}$, các tập $\{1\}$ và $\{2, 3\}$ đều là những tập sinh tối tiểu của $\mathbb{Z}$, với số phần tử khác nhau. Trên một vành địa phương, điều này không thể xảy ra.

::: proposition prop:jrad-minimal-generators (Các tập sinh tối tiểu) {lean="none: thư viện này chưa phát biểu các hệ sinh tối tiểu và các cơ sở"}
Cho $R$ là một vành địa phương với $\mathfrak{m} = J(R)$ và $D = R/\mathfrak{m}$, và cho $M$ là hữu hạn sinh. Khi đó $M/\mathfrak{m}M$ là một không gian vectơ trên vành chia $D$ có số chiều hữu hạn $d$. Một tập hữu hạn $m_1, \dots, m_n$ là một tập sinh tối tiểu của $M$ đúng khi các ảnh tạo thành một cơ sở của $M/\mathfrak{m}M$. Vậy mọi tập sinh tối tiểu đều có $d$ phần tử.
:::

::: proof
Iđêan $\mathfrak{m}$ linh hóa $M/\mathfrak{m}M$, nên $M/\mathfrak{m}M$ là một $D$-môđun, sinh bởi các ảnh của một hệ phần tử sinh bất kỳ của $M$. Cho $m_1, \dots, m_n$ là một tập sinh tối tiểu. Các ảnh sinh ra không gian. Nếu chúng phụ thuộc tuyến tính, một ảnh sẽ nằm trong không gian sinh bởi các ảnh còn lại. Khi đó các ảnh còn lại sinh ra $M/\mathfrak{m}M$, và theo @cor:jrad-lift-generators các phần tử tương ứng sinh ra $M$, trái với tính tối tiểu. Vậy các ảnh tạo thành một cơ sở. Ngược lại, nếu các ảnh tạo thành một cơ sở, các $m_i$ sinh ra $M$ theo @cor:jrad-lift-generators. Một tập con thực sự có các ảnh không sinh ra không gian, nên nó không sinh ra $M$. Các cơ sở của một $D$-không gian vectơ có cùng số phần tử, theo @thm:lmod-ibn-division.
:::

Trong $R = k[[x, y]]$, các phần tử khả nghịch là các chuỗi có hệ số tự do $\neq 0$, nên $R$ là địa phương với $\mathfrak{m} = (x, y)$. Đặt $I = (x^2, xy, y^2)$. Khi đó $\mathfrak{m}I$ là tập các chuỗi không có số hạng bậc dưới $3$, và $I/\mathfrak{m}I$ có cơ sở $x^2$, $xy$, $y^2$. Vậy mọi tập sinh tối tiểu của $I$ đều có $3$ phần tử. Tập $\{x^2, xy, y^2, x^2 + y^3\}$ sinh ra $I$ và không tối tiểu, vì $x^2 + y^3$ và $x^2$ có cùng ảnh.

## Các môđun xạ ảnh trên một vành địa phương

::: proposition prop:jrad-local-free (Các môđun xạ ảnh trên một vành địa phương là tự do)
Cho $R$ là một vành địa phương. Mỗi $R$-môđun trái xạ ảnh hữu hạn sinh $P$ là tự do.
:::

::: proof
Đặt $\mathfrak{m} = J(R)$, $D = R/\mathfrak{m}$, và chọn $x_1, \dots, x_n \in P$ có ảnh tạo thành một cơ sở của $P/\mathfrak{m}P$. Cho $p : R^n \to P$ gửi $e_i$ thành $x_i$. Nó là toàn ánh theo @cor:jrad-lift-generators. Vì $P$ là xạ ảnh, $p$ chẻ ra (@thm:proj-equivalent), nên $R^n \cong P \oplus K$ với $K = \ker p$. Khi đó $K$ là hữu hạn sinh, như ảnh của $R^n$ qua phép chiếu. Rút gọn modulo $\mathfrak{m}$ cho $D^n \cong P/\mathfrak{m}P \oplus K/\mathfrak{m}K$. So sánh số chiều cho $n = n + \dim_D K/\mathfrak{m}K$, nên $K = \mathfrak{m}K$. Theo @thm:jrad-nakayama, $K = 0$, và $p$ là một đẳng cấu.
:::

::: lean prop:jrad-local-free
:::

Không có điều kiện địa phương, mệnh đề không còn đúng. Trong $T_2(k)$, vốn không địa phương, cột thứ nhất $T_2(k) E_{11} = k E_{11}$ là một hạng tử trực tiếp của vành, nên nó là xạ ảnh. Nó có số chiều $1$, còn một môđun tự do $T_2(k)^n$ có số chiều $3n$.

::: check chk:jrad-nakayama
1. Các phần tử $(3, 1)$ và $(1, 3)$ có sinh ra $(\mathbb{Z}/9)^2$ không?
2. Trên $\mathbb{Z}_{(3)}$, $\{2, 3\}$ có phải là một tập sinh tối tiểu của vành không? Một tập sinh tối tiểu có bao nhiêu phần tử?
3. Tìm một tập sinh tối tiểu của iđêan $(x^2, x^3)$ của $k[[x]]$.
:::
