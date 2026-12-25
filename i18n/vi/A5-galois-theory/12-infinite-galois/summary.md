---
title: Tóm tắt
source: content/A5-galois-theory/12-infinite-galois/summary.md
source_hash: "36b00af2"
translator: agent
reviewed_by: ""
---

- Hợp của một xích các trường có kích thước $p^{n!}$ là một bao đóng đại số $\overline{\mathbb{F}}_p$ của $\mathbb{F}_p$. Nó có một trường con $\mathbb{F}_{p^d}$ cho mỗi $d$, với $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^d}$ khi và chỉ khi $m \mid d$ (@prop:igal-closure-fp).
- Các số nguyên profinite $\widehat{\mathbb{Z}}$ là các họ tương thích $(a_n)$ với $a_n \in \mathbb{Z}/n$ (@def:igal-zhat). Các tự đẳng cấu của $\overline{\mathbb{F}}_p$ tạo thành một nhóm đẳng cấu với $\widehat{\mathbb{Z}}$, với Frobenius là số nguyên 1 (@thm:igal-galois-fp).
- Họ với $e_n \equiv 0$ trên phần lũy thừa của 2 của $n$ và $e_n \equiv 1$ trên phần lẻ không phải là một số nguyên. Vậy tự đẳng cấu của nó không phải là một lũy thừa của Frobenius (@ex:igal-not-power). Một lũy thừa của Frobenius trùng với nó trên mọi tập hữu hạn các tầng.
- Giới hạn ngược của các nhóm là nhóm các họ tương thích trong một tích (@def:igal-inverse-limit). Một nhóm profinite là một giới hạn ngược của các nhóm hữu hạn (@def:igal-profinite-group). Các số nguyên $p$-adic là $\mathbb{Z}_p = \varprojlim \mathbb{Z}/p^k$, và $\widehat{\mathbb{Z}} \cong \prod_\ell \mathbb{Z}_\ell$ (@prop:igal-zhat-product).
- Nhóm Galois của một mở rộng Galois vô hạn là giới hạn ngược của các nhóm của các mở rộng con Galois hữu hạn của nó (@thm:igal-galois-limit). Các tự đẳng cấu của các mảnh hữu hạn mở rộng được lên toàn bộ trường khi trường đó đếm được (@prop:igal-extend).
- Trong tôpô Krull, các nhóm con mở chứa một $\operatorname{Gal}(L/E)$ nào đó với $E$ hữu hạn (@def:igal-krull). Các nhóm con mở là đóng và có chỉ số hữu hạn, và các nhóm con đóng có chỉ số hữu hạn là mở (@prop:igal-closed-open).
- Định lý cơ bản cho tương ứng giữa các trường trung gian và các nhóm con đóng. Trường cố định của một nhóm con $H$ bất kỳ có nhóm $\overline{H}$ (@thm:igal-fundamental). Nhóm con $\langle\operatorname{Fr}\rangle$ trù mật trong $\widehat{\mathbb{Z}}$ và chỉ cố định $\mathbb{F}_p$.
- Nhóm Galois của $\mathbb{Q}(\zeta_{p^\infty})$ là $\mathbb{Z}_p^\times$, và nhóm Galois của mở rộng abel cực đại $\mathbb{Q}^{\mathrm{ab}}$ là $\widehat{\mathbb{Z}}^\times$ (@thm:igal-cyclotomic).
- Căn bậc hai của mọi số nguyên tố cho nhóm $(\mathbb{Z}/2)^{\mathbb{N}}$ các dãy dấu, với đếm được trường con bậc hai (@prop:igal-square-roots). Nhóm này có không đếm được nhóm con chỉ số 2, và tất cả trừ đếm được nhóm trong số đó là trù mật với trường cố định $\mathbb{Q}$ (@prop:igal-index-two).
- Nhóm Galois tuyệt đối $G_K$ là nhóm của bao đóng tách được (@sec:igal-absolute). Nó là $\widehat{\mathbb{Z}}$ với một trường hữu hạn và $\mathbb{Z}/2$ với $\mathbb{R}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\widehat{\mathbb{Z}}$ | các số nguyên profinite, giới hạn ngược của các nhóm $\mathbb{Z}/n$ | @sec:igal-closure-fp |
| $\varprojlim G_n$ | giới hạn ngược của một hệ ngược các nhóm $G_n$ | @sec:igal-limits |
| $\mathbb{Z}_p$ | vành các số nguyên $p$-adic, giới hạn ngược của các vành $\mathbb{Z}/p^k$ | @sec:igal-limits |
| $\mathbb{Q}^{\mathrm{ab}}$ | mở rộng abel cực đại của $\mathbb{Q}$, sinh bởi mọi căn của đơn vị | @sec:igal-cyclotomic |
| $G_K$ | nhóm Galois tuyệt đối của một trường $K$ | @sec:igal-absolute |
