---
title: Các tháp chia đường tròn
source: content/A5-galois-theory/12-infinite-galois/05-igal-cyclotomic.md
source_hash: "1065c7fc"
translator: agent
reviewed_by: ""
---

Chương 7 đã tìm ra $\operatorname{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q}) \cong (\mathbb{Z}/n)^\times$ với mỗi $n$. Ghép các tầng lại với nhau cho các nhóm Galois vô hạn đầu tiên trên $\mathbb{Q}$. Chúng là các nhóm phần tử khả nghịch của các vành trong @sec:igal-limits.

## Tháp các căn của đơn vị có cấp là lũy thừa của p

Cố định một số nguyên tố $p$, và đặt $\zeta_{p^k} = e^{2\pi i/p^k}$. Khi đó $\zeta_{p^{k+1}}^p = \zeta_{p^k}$, nên các trường $\mathbb{Q}(\zeta_p) \subseteq \mathbb{Q}(\zeta_{p^2}) \subseteq \cdots$ tạo thành một xích. Hợp $\mathbb{Q}(\zeta_{p^\infty})$ của chúng được sinh bởi mọi căn của đơn vị có cấp là lũy thừa của $p$.

Theo cùng cách đó, gọi $\mathbb{Q}^{\mathrm{ab}}$ là trường sinh bởi mọi căn của đơn vị trên $\mathbb{Q}$, tức là hợp của mọi $\mathbb{Q}(\zeta_n)$. Cả hai trường đều Galois trên $\mathbb{Q}$: mỗi phần tử nằm trong một $\mathbb{Q}(\zeta_n)$ nào đó, mà trường này là Galois. Cả hai trường đều đếm được, nên @thm:igal-fundamental áp dụng được.

::: theorem thm:igal-cyclotomic (Nhóm Galois của các tháp chia đường tròn) {lean="none: Mathlib không có mở rộng abel cực đại của Q và không có nhóm Galois của các tháp chia đường tròn vô hạn"}
1. Với $\sigma \in \operatorname{Gal}(\mathbb{Q}^{\mathrm{ab}}/\mathbb{Q})$, gọi $a_n \in (\mathbb{Z}/n)^\times$ là lớp có $\sigma(\zeta_n) = \zeta_n^{a_n}$. Khi đó $\sigma \mapsto (a_n)_n$ là một đẳng cấu
$$ \operatorname{Gal}(\mathbb{Q}^{\mathrm{ab}}/\mathbb{Q}) \to \widehat{\mathbb{Z}}^\times = \varprojlim (\mathbb{Z}/n)^\times . $$
2. Theo cùng cách đó, $\sigma \mapsto (a_{p^k})_k$ là một đẳng cấu $\operatorname{Gal}(\mathbb{Q}(\zeta_{p^\infty})/\mathbb{Q}) \to \mathbb{Z}_p^\times$.
:::

::: proof
1. Mỗi mở rộng con hữu hạn của $\mathbb{Q}^{\mathrm{ab}}$ được sinh bởi hữu hạn phần tử, nên nó nằm trong một $\mathbb{Q}(\zeta_n)$ nào đó. Do đó một họ tương thích trên các trường $\mathbb{Q}(\zeta_n)$ thì tương thích trên toàn bộ $\mathcal{E}$. Vậy theo @thm:igal-galois-limit, ta chỉ cần mô tả các họ $(\sigma_n)$ với $\sigma_n \in \operatorname{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q})$.

Theo @thm:cycl-galois-group, $\sigma_n(\zeta_n) = \zeta_n^{a_n}$ với đúng một $a_n \in (\mathbb{Z}/n)^\times$. Cho $m \mid n$. Khi đó $\zeta_m = \zeta_n^{n/m}$, nên $\sigma_n(\zeta_m) = \zeta_n^{a_n n/m} = \zeta_m^{a_n}$. Vậy thu hẹp của $\sigma_n$ là $\sigma_m$ khi và chỉ khi $a_n \equiv a_m \pmod m$. Các họ tương thích gồm các phần tử khả nghịch là các phần tử khả nghịch của $\widehat{\mathbb{Z}}$, vì các nghịch đảo cũng tạo thành một họ tương thích.

2. Cùng lập luận đó chạy trên xích $\mathbb{Q}(\zeta_{p^k})$.
:::

Ánh xạ $\sigma \mapsto (a_n)$ được gọi là đặc trưng chia đường tròn. Phép liên hợp phức gửi mỗi $\zeta_n$ tới $\zeta_n^{-1}$, nên nó là phần tử $-1$.

Tên gọi $\mathbb{Q}^{\mathrm{ab}}$ đến từ định lý Kronecker-Weber (@thm:cycl-kronecker-weber). Mọi mở rộng abel hữu hạn của $\mathbb{Q}$ trong $\mathbb{C}$ nằm trong một $\mathbb{Q}(\zeta_n)$ nào đó. Vậy $\mathbb{Q}^{\mathrm{ab}}$ là **mở rộng abel cực đại** của $\mathbb{Q}$: hợp của mọi mở rộng abel hữu hạn của $\mathbb{Q}$ trong $\mathbb{C}$. Nhóm Galois $\widehat{\mathbb{Z}}^\times \cong \prod_\ell \mathbb{Z}_\ell^\times$ của nó là abel, đúng như phải thế.

## Các phần tử khả nghịch của các số nguyên p-adic

Cấu trúc của $(\mathbb{Z}/p^k)^\times$ đã biết từ A3 (@prop:fab-units-structure). Với một số nguyên tố lẻ $p$, nhóm này là cyclic cấp $(p - 1)p^{k-1}$. Với $p = 3$, số 2 sinh ra nhóm này ở mọi tầng: cấp của nó modulo $3^k$ là $2 \cdot 3^{k-1}$, và phép kiểm thử kiểm tra điều này đến $k = 8$. Vậy các lũy thừa của $\sigma_2$, với $\sigma_2(\zeta_{3^k}) = \zeta_{3^k}^2$, trù mật trong $\operatorname{Gal}(\mathbb{Q}(\zeta_{3^\infty})/\mathbb{Q})$.

Các phần tử khả nghịch $x \equiv 1 \pmod 3$ tạo thành một nhóm con đóng $1 + 3\mathbb{Z}_3$ có chỉ số 2, là hạt nhân của phép rút gọn về $(\mathbb{Z}/3)^\times$. Modulo $3^k$, nhóm này được sinh bởi $4 = 1 + 3$, có cấp $3^{k-1}$. Vậy $\mathbb{Z}_3^\times = \{\pm 1\} \times (1 + 3\mathbb{Z}_3)$. Ánh xạ $a \mapsto 4^a$ trên các lớp dư mở rộng được thành một đẳng cấu $\mathbb{Z}_3 \to 1 + 3\mathbb{Z}_3$ (@exr:igal-units-3).

Với $p = 2$, nhóm $(\mathbb{Z}/2^k)^\times$ là $\{\pm 1\} \times \langle 5\rangle$ với $k \geq 3$, trong đó 5 có cấp $2^{k-2}$. Vậy $\mathbb{Z}_2^\times \cong \{\pm 1\} \times \mathbb{Z}_2$ (@exr:igal-units-2).

## Mở rộng Z_3 chia đường tròn

Theo @thm:igal-fundamental, các nhóm con đóng của $\mathbb{Z}_3^\times$ cho các trường con của $\mathbb{Q}(\zeta_{3^\infty})$. Đặt $L = \mathbb{Q}(\zeta_{3^\infty})$. Nhóm con $\{\pm 1\}$, sinh bởi phép liên hợp phức, là hữu hạn và do đó đóng (@exr:igal-finite-closed). Trường cố định của nó là trường con thực $F = L \cap \mathbb{R}$. Trường đó là hợp của các trường $\mathbb{Q}(\cos(2\pi/3^k))$, có bậc $\varphi(3^k)/2 = 3^{k-1}$ trên $\mathbb{Q}$. Nhóm của nó là
$$ \operatorname{Gal}(F/\mathbb{Q}) \cong \mathbb{Z}_3^\times/\{\pm 1\} \cong 1 + 3\mathbb{Z}_3 \cong \mathbb{Z}_3 . $$
Trang bị cho $\mathbb{Z}_3$ tôpô chuyển từ $\operatorname{Gal}(F/\mathbb{Q})$ sang qua $a \mapsto 4^a$. Các tập mở cơ bản của nó là các lớp kề $a + 3^k\mathbb{Z}_3$. Các nhóm con đóng của $\mathbb{Z}_3$ là $\{0\}$ và các $3^k\mathbb{Z}_3$ (@exr:igal-units-3). Vậy các trường con của $F$ là $F$ và một trường bậc $3^k$ với mỗi $k$, tạo thành một xích duy nhất (@fig:igal-zeta3-tower). Trường $F$ là mở rộng $\mathbb{Z}_3$ chia đường tròn của $\mathbb{Q}$.

::: figure fig:igal-zeta3-tower {fig=a5-igal-zeta3-tower width=0.95}
Tháp $\mathbb{Q}(\zeta_{3^\infty})$. Cột bên phải: $\mathbb{Q}(\zeta_3) \subset \mathbb{Q}(\zeta_9) \subset \mathbb{Q}(\zeta_{27}) \subset \cdots$, có bậc $2, 6, 18$ trên $\mathbb{Q}$. Cột bên trái: các trường con thực $\mathbb{Q} \subset \mathbb{Q}(\cos\frac{2\pi}{9}) \subset \mathbb{Q}(\cos\frac{2\pi}{27}) \subset \cdots$, có bậc $1, 3, 9$. Các hợp $F$ và $\mathbb{Q}(\zeta_{3^\infty})$ của chúng nằm ở trên cùng. Các bước theo chiều dọc có bậc 3 và các bước theo chiều ngang có bậc 2. Cột bên trái là trường cố định của $\{\pm 1\}$, với nhóm $\mathbb{Z}_3$.
:::

::: check chk:igal-cyclotomic
1. Phần tử nào của $\mathbb{Z}_5^\times$ là phép liên hợp phức trên $\mathbb{Q}(\zeta_{5^\infty})$? Cho phần tử đó đến tầng $5^3$.
2. Tìm cấp của 2 modulo 9 và modulo 27.
3. Bậc của $\mathbb{Q}(\cos(2\pi/81))$ trên $\mathbb{Q}$ là bao nhiêu?
:::
