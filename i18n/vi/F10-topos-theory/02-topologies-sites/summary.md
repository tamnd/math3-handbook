---
title: "Tóm tắt"
source: content/F10-topos-theory/02-topologies-sites/summary.md
source_hash: "6f532577"
translator: agent
reviewed_by: ""
---

- Một tôpô Grothendieck cho mỗi vật một tập các sàng phủ, với tính cực đại, tính ổn định và tính bắc cầu (@def:gtop-topology). Các sàng lớn hơn và các giao hữu hạn của các sàng phủ đều phủ (@prop:gtop-saturation).
- Một họ tương thích trên một sàng là một ánh xạ tiền bó đi ra từ sàng ấy. Một phần tử dán mở rộng ánh xạ ấy lên tiền bó biểu diễn được (@prop:gtop-matching-map).
- Các ví dụ đầu tiên là tôpô tầm thường, tôpô lớn nhất và tôpô phủ mở. Một tập sắp thứ tự bộ phận có tôpô trù mật (@def:gtop-dense). Các sàng khác rỗng tạo thành tôpô nguyên tử khi và chỉ khi điều kiện hình vuông đúng (@prop:gtop-atomic), như trong $\mathsf{FinInj}^{\mathrm{op}}$.
- Một cơ sở cho biết những họ mũi tên nào là họ phủ. Tôpô của nó có các sàng phủ là các sàng chứa một họ phủ (@prop:gtop-basis), và nhiều cơ sở khác nhau sinh ra cùng một tôpô.
- Trong một khung, các sàng $S$ trên $a$ với $\bigvee S = a$ tạo thành một tôpô (@prop:gtop-join-topology). Các phần tử chính quy của một khung tạo thành một đại số Boole đầy đủ (@prop:gtop-regular-elements). Với đường thẳng, khung này không phải là khung các tập mở của một không gian nào.
- Một bó trên một site có đúng một phần tử dán cho mỗi họ tương thích trên một sàng phủ (@def:gtop-sheaf). Chỉ cần kiểm tra các họ của một cơ sở (@prop:gtop-sheaf-basis).
- Với mỗi tập các tiền bó, có một tôpô lớn nhất mà mọi tiền bó ấy đều là bó đối với nó (@thm:gtop-finest). Với các tiền bó biểu diễn được, đó là tôpô chính tắc, và các sàng phủ của nó vẫn là sàng đối giới hạn sau mỗi phép kéo lùi (@thm:gtop-canonical).
- Trên $\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}}$, các phủ $R \to R[1/f_i]$ với $(f_1, \dots, f_n) = R$ tạo thành một cơ sở (@prop:gtop-zariski-basis). Họ rỗng phủ vành không, và site Zariski là dưới chính tắc (@thm:gtop-zariski-subcanonical).
- Các tôpô trên một phạm trù nhỏ tạo thành một dàn đầy đủ, trong đó giao $\bigwedge$ là giao của các tập (@prop:gtop-lattice). Một tập sắp thứ tự bộ phận hữu hạn có $n$ phần tử có đúng $2^n$ tôpô, một tôpô $J_X$ cho mỗi tập con $X$ (@thm:gtop-finite-poset).
- Gói `examples/F10/sites` kiểm tra các tiên đề, tìm mọi tôpô trên các phạm trù nhỏ và kiểm tra điều kiện bó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\top_c$ | sàng cực đại trên một vật $c$ | @sec:gtop-sieve-calculus |
| $\langle F \rangle$ | sàng sinh bởi một họ $F$ các mũi tên | @sec:gtop-sieve-calculus |
| ${\downarrow} p$ | tập các phần tử $q \le p$ của một tập sắp thứ tự bộ phận | @sec:gtop-sieve-calculus |
| $J(c)$ | tập các sàng phủ của một vật $c$ đối với một tôpô $J$ | @sec:gtop-topologies |
| $\mathsf{FinInj}$ | phạm trù các tập con hữu hạn của một tập vô hạn đếm được, với các đơn ánh | @sec:gtop-topologies |
| $\mathsf{Sh}(\mathcal{C}, J)$ | phạm trù các bó trên một site $(\mathcal{C}, J)$ | @sec:gtop-sheaves |
| $J_{\mathcal{P}}$ | tôpô lớn nhất mà mỗi tiền bó trong một tập $\mathcal{P}$ là một bó đối với nó | @sec:gtop-canonical |
| $J_{\mathrm{can}}$ | tôpô chính tắc của một phạm trù nhỏ | @sec:gtop-canonical |
| $\mathsf{CRing}_{\mathrm{fp}}$ | phạm trù các vành giao hoán có trình bày hữu hạn | @sec:gtop-zariski |
| $R[1/f]$ | vành $R[x]/(xf - 1)$, trong đó $f$ trở thành phần tử khả nghịch | @sec:gtop-zariski |
| $J_X$ | tôpô trên một tập sắp thứ tự bộ phận trong đó một sàng trên $p$ phủ nếu nó chứa $X \cap {\downarrow} p$ | @sec:gtop-lattice |
