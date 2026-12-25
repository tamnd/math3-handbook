---
title: Tính khớp phải
source: content/A6-modules/05-tensor-modules/04-tnsm-right-exact.md
source_hash: "4232c536"
translator: agent
reviewed_by: ""
---

## Tích tensor của các ánh xạ

Cho $f : M \to M'$ và $g : N \to N'$ lần lượt là các đồng cấu môđun phải và môđun trái trên $R$. Ánh xạ $(m, n) \mapsto f(m) \otimes g(n)$ cộng tính theo từng biến và cân bằng:
$$ f(mr) \otimes g(n) = f(m)r \otimes g(n) = f(m) \otimes r\,g(n) = f(m) \otimes g(rn) . $$
Vậy @thm:tnsm-universal cho một đồng cấu $f \otimes g : M \otimes_R N \to M' \otimes_R N'$ với
$$ (f \otimes g)(m \otimes n) = f(m) \otimes g(n) . $$
Kiểm tra trên các tensor thuần, ta được $(f'f) \otimes (g'g) = (f' \otimes g')(f \otimes g)$ và $\mathrm{id}_M \otimes \mathrm{id}_N = \mathrm{id}$. Với không gian vectơ, đây là ánh xạ của @prop:tp-map-product. Ta viết $f \otimes 1$ thay cho $f \otimes \mathrm{id}_N$.

## Một đơn ánh trở thành ánh xạ không

Dãy
$$ 0 \to \mathbb{Z} \xrightarrow{\ 2\ } \mathbb{Z} \xrightarrow{\ \pi\ } \mathbb{Z}/2 \to 0 $$
là khớp (@ex:exsq-two). Ta lấy tích tensor của nó với $\mathbb{Z}/2$. Theo @prop:tnsm-unit và @prop:tnsm-cyclic-groups, mỗi số hạng trở thành $\mathbb{Z}/2$, và ánh xạ đầu tiên trở thành
$$ (2 \otimes \mathrm{id})(k \otimes b) = 2k \otimes b = k \otimes 2b = k \otimes 0 = 0 , $$
còn $\pi \otimes \mathrm{id}$ là một đẳng cấu. Dãy mới
$$ \mathbb{Z}/2 \xrightarrow{\ 0\ } \mathbb{Z}/2 \xrightarrow{\ \cong\ } \mathbb{Z}/2 \to 0 $$
là khớp, nhưng không còn khớp khi thêm $0 \to$ vào đầu (@fig:tnsm-not-left-exact). Sai khác đẳng cấu $2\mathbb{Z} \cong \mathbb{Z}$, đây chính là @ex:tnsm-2z.

::: figure fig:tnsm-not-left-exact {fig=a6-tnsm-not-left-exact width=0.9}
Phép lấy tích tensor có thể phá hỏng một đơn ánh. (a) Phép nhân với $2$ trên $\mathbb{Z}$ là đơn ánh; các số lẻ, vẽ rỗng, không nằm trong ảnh của nó. (b) Tích tensor của nó với $\mathbb{Z}/2$ là ánh xạ $2 \otimes \mathrm{id}$ của $\mathbb{Z} \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$. Ánh xạ này biến $1 \otimes 1$ thành $2 \otimes 1 = 1 \otimes 2 = 0$, nên nó là ánh xạ không.
:::

Vậy phép lấy tích tensor không khớp trái, nhưng nó khớp phải.

## Tính khớp phải

::: theorem thm:tnsm-right-exact (Tích tensor là khớp phải)
Cho $N$ là một $R$-môđun trái và cho
$$ M' \xrightarrow{\ f\ } M \xrightarrow{\ g\ } M'' \to 0 $$
là một dãy khớp các $R$-môđun phải. Khi đó
$$ M' \otimes_R N \xrightarrow{\ f \otimes 1\ } M \otimes_R N \xrightarrow{\ g \otimes 1\ } M'' \otimes_R N \to 0 $$
là khớp. Tương tự, một dãy khớp $N' \to N \to N'' \to 0$ các $R$-môđun trái cho một dãy khớp $M \otimes_R N' \to M \otimes_R N \to M \otimes_R N'' \to 0$ với mỗi $R$-môđun phải $M$.
:::

::: proof
Ta chứng minh phần đầu. Đặt $L = \operatorname{im}(f \otimes 1)$.

$g \otimes 1$ là toàn ánh, vì mỗi tensor thuần $g(m) \otimes n$ của $M'' \otimes_R N$ bằng $(g \otimes 1)(m \otimes n)$.

$L \subseteq \ker(g \otimes 1)$, vì $(g \otimes 1)(f \otimes 1) = (gf) \otimes 1 = 0$.

$\ker(g \otimes 1) \subseteq L$. Ánh xạ $g \otimes 1$ cảm sinh $\bar g : (M \otimes_R N)/L \to M'' \otimes_R N$ với $\bar g(m \otimes n + L) = g(m) \otimes n$. Ta xây dựng một nghịch đảo trái $h$ của $\bar g$. Với $m'' \in M''$, chọn $m$ với $g(m) = m''$, và đặt
$$ \beta(m'', n) = m \otimes n + L . $$
Giá trị này không phụ thuộc vào $m$: nếu $g(m_1) = m''$ thì $m - m_1 = f(m')$ với một $m'$ nào đó, nên $(m - m_1) \otimes n \in L$. Ánh xạ $\beta$ cân bằng, vì $g(m + m_1) = g(m) + g(m_1)$, $g(mr) = g(m)r$ và $mr \otimes n = m \otimes rn$. Vậy @thm:tnsm-universal cho $h$ với $h(g(m) \otimes n) = m \otimes n + L$. Khi đó $h\bar g$ giữ cố định các lớp $m \otimes n + L$, và các lớp này sinh ra $(M \otimes_R N)/L$, nên $h\bar g = \mathrm{id}$. Do đó $\bar g$ là đơn ánh và $\ker(g \otimes 1) = L$.
:::

::: lean thm:tnsm-right-exact
:::

Vậy $M'' \otimes_R N$ là thương của $M \otimes_R N$ theo ảnh của $M' \otimes_R N$. Chương 7 gọi một môđun $N$ là phẳng khi $- \otimes_R N$ biến mọi đơn ánh thành đơn ánh, và do đó biến mọi dãy khớp thành dãy khớp. Theo ví dụ trên, $\mathbb{Z}/2$ không phẳng trên $\mathbb{Z}$.

## Tổng trực tiếp

::: proposition prop:tnsm-direct-sums (Tích tensor và tổng trực tiếp)
Cho $(M_i)_{i \in I}$ là một họ các $R$-môđun phải và $N$ là một $R$-môđun trái. Khi đó
$$ \Bigl(\bigoplus_{i \in I} M_i\Bigr) \otimes_R N \cong \bigoplus_{i \in I} (M_i \otimes_R N), \qquad (m_i)_i \otimes n \mapsto (m_i \otimes n)_i . $$
Tương tự, $M \otimes_R \bigoplus_j N_j \cong \bigoplus_j (M \otimes_R N_j)$ với một $R$-môđun phải $M$ và một họ các $R$-môđun trái $N_j$.
:::

::: proof
Với $m = (m_i)_i$, chỉ có hữu hạn $m_i$ khác không, nên $(m, n) \mapsto (m_i \otimes n)_i$ là một ánh xạ cân bằng vào $\bigoplus_i (M_i \otimes_R N)$. Vậy @thm:tnsm-universal cho $\Phi$ với $\Phi(m \otimes n) = (m_i \otimes n)_i$. Với các phép nhúng $\iota_i$ (@def:modh-direct-sum), đặt $\Psi(x) = \sum_i (\iota_i \otimes 1)(x_i)$. Khi đó $\Psi\Phi(m \otimes n) = m \otimes n$, và $\Phi\Psi(x) = x$ khi $x$ chỉ có một tọa độ khác không $x_k = m_k \otimes n$. Các phần tử như vậy sinh ra tổng trực tiếp, nên $\Phi$ và $\Psi$ là nghịch đảo của nhau.
:::

::: lean prop:tnsm-direct-sums
:::

Chẳng hạn, $(\mathbb{Z} \oplus \mathbb{Z}/4) \otimes \mathbb{Z}/10 \cong \mathbb{Z}/10 \oplus \mathbb{Z}/2$.

## Môđun tự do

Một [[free-module|môđun tự do]] là một tổng trực tiếp các bản sao của $R$ (@def:modh-free).

::: theorem thm:tnsm-free (Tích tensor của các môđun tự do)
Cho $R$ là một vành.

1. Với mỗi $R$-môđun trái $M$, $R^n \otimes_R M \cong M^n$ như các $R$-môđun trái, qua $(r_1, \dots, r_n) \otimes m \mapsto (r_1 m, \dots, r_n m)$.
2. Cho $R$ giao hoán, và cho $E$ và $F$ là các $R$-môđun tự do với các cơ sở $(e_i)_{i \in I}$ và $(f_j)_{j \in J}$. Khi đó các tensor $e_i \otimes f_j$ lập thành một cơ sở của $E \otimes_R F$. Vậy $R^m \otimes_R R^n \cong R^{mn}$.
:::

::: proof
1. Theo @prop:tnsm-direct-sums và @prop:tnsm-unit,
$$ R^n \otimes_R M \cong \bigoplus_{i = 1}^n (R \otimes_R M) \cong M^n, \qquad (r_i)_i \otimes m \mapsto (r_i \otimes m)_i \mapsto (r_i m)_i . $$
Cả hai ánh xạ đều $R$-tuyến tính đối với tác động của @prop:tnsm-bimodule.
2. Viết $E = \bigoplus_i R e_i$. Như trong mục 1, @prop:tnsm-direct-sums và @prop:tnsm-unit cho $E \otimes_R F \cong \bigoplus_{i \in I} F$, và $e_i \otimes f_j$ đi tới $f_j$ ở vị trí $i$. Các phần tử này lập thành một cơ sở của $\bigoplus_i F$.
:::

::: lean thm:tnsm-free
:::

Với $x = \sum_i x_i e_i$ và $y = \sum_j y_j f_j$, ta có $x \otimes y = \sum_{i, j} x_i y_j\, e_i \otimes f_j$, với ma trận hệ số $x y^{\mathsf T}$. Chẳng hạn, trong $\mathbb{Z}^2 \otimes \mathbb{Z}^3$, $(1, 2) \otimes (3, -1, 4)$ có các hệ số $\begin{pmatrix} 3 & -1 & 4 \\ 6 & -2 & 8 \end{pmatrix}$. Một tensor thuần có ma trận hệ số hạng không quá $1$, nên $e_1 \otimes f_1 + e_2 \otimes f_2$ không phải là một tensor thuần.

## Tích tensor từ một trình bày

Tính khớp phải biến một trình bày của $M$ thành một trình bày của $M \otimes_R N$. Cho $R$ giao hoán và cho $M = R^l / AR^k$ với $A$ là một ma trận cỡ $l \times k$ (@def:modh-presentation), sao cho $R^k \xrightarrow{A} R^l \to M \to 0$ là khớp. Theo @thm:tnsm-right-exact và mục 1 của @thm:tnsm-free,
$$ N^k \xrightarrow{\ A\ } N^l \to M \otimes_R N \to 0 $$
là khớp, trong đó $A$ tác động trên các cột phần tử của $N$: $e_j \otimes n$ đi tới $Ae_j \otimes n = \sum_i a_{ij}\, e_i \otimes n$, tức là cột $(a_{1j} n, \dots, a_{lj} n)$. Vậy $M \otimes_R N \cong N^l / AN^k$. Với $N = R/I$, đây là môđun được trình bày bởi $A$ với các phần tử của ma trận được đọc theo modulo $I$.

Lấy $M = \mathbb{Z}^2/A\mathbb{Z}^2$ với $A = \begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix}$. Theo modulo $2$, $A$ bằng $0$, nên $M \otimes \mathbb{Z}/2 \cong (\mathbb{Z}/2)^2$. Theo modulo $5$, $A$ bằng $\begin{pmatrix} 4 & 1 \\ 1 & 4 \end{pmatrix}$, có hạng $1$ trên $\mathbb{Z}/5$, nên $M \otimes \mathbb{Z}/5 \cong \mathbb{Z}/5$. Dạng chuẩn Smith $\operatorname{diag}(2, 10)$ của $A$ cho $M \cong \mathbb{Z}/2 \oplus \mathbb{Z}/10$, và @eq:tnsm-groups cho cùng kết quả. Phương pháp này không cần dạng chuẩn Smith.

::: check chk:tnsm-right-exact
1. Lấy tích tensor của $0 \to \mathbb{Z} \xrightarrow{3} \mathbb{Z} \to \mathbb{Z}/3 \to 0$ với $\mathbb{Z}/3$. Những ánh xạ nào trở thành ánh xạ không, và tính khớp bị mất ở đâu?
2. Lấy tích tensor của cùng dãy đó với $\mathbb{Z}/2$. Kết quả có khớp không, khi thêm $0 \to$ vào đầu?
3. Viết $(1, 2) \otimes (3, 1)$ trong $\mathbb{Z}^2 \otimes \mathbb{Z}^2$ theo cơ sở $e_i \otimes f_j$.
4. Tìm $(\mathbb{Z} \oplus \mathbb{Z}/3) \otimes \mathbb{Z}/6$ bằng @prop:tnsm-direct-sums.
:::
