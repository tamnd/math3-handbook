---
title: "Tóm tắt"
source: content/F10-topos-theory/04-giraud/summary.md
source_hash: "632e1acc"
translator: agent
reviewed_by: ""
---

- Một đối tích là rời và ổn định khi các phép nhúng của nó là các đơn cấu, hai phép nhúng khác nhau có tích thớ là vật đầu, và kéo lùi theo một ánh xạ bất kỳ cho một đối tích (@def:gira-disjoint). Các bó có các tổng như vậy (@prop:gira-sums), còn các nhóm abel thì không.
- Một quan hệ tương đương nội tại là hữu hiệu khi nó có một bộ đối cân bằng và là cặp hạt nhân của bộ đối cân bằng ấy. Trong một phạm trù các bó, mỗi quan hệ tương đương là hữu hiệu, mỗi toàn cấu là hữu hiệu, và các toàn cấu ổn định qua kéo lùi (@thm:gira-exactness). Trong các không gian, hai điều đầu không thỏa mãn.
- Một tập sinh phát hiện mỗi cặp ánh xạ khác nhau (@def:gira-generating-set). Khi đó mỗi vật là một thương của một tổng các vật sinh, với các quan hệ cũng đến từ các vật sinh (@thm:gira-generators). Các vật con và các thương tạo thành các tập (@prop:gira-well-powered).
- Định lý Giraud: một phạm trù nhỏ địa phương là một topos Grothendieck khi và chỉ khi nó thỏa mãn năm điều kiện (@thm:gira-giraud). Nó có các giới hạn hữu hạn, và các tổng nhỏ rời và ổn định. Các quan hệ tương đương là hữu hiệu, và các toàn cấu là hữu hiệu và ổn định. Có một tập sinh. Ngoài các tổng và các thương, không có đối giới hạn nào được giả thiết.
- Site có các vật sinh làm các vật và các sàng toàn cấu đồng thời làm các phủ (@lem:gira-topology). Hàm tử $X \mapsto \mathcal{E}(-, X)$ vào các bó trên site là đầy đủ và trung thành (@lem:gira-restricted-yoneda), và mỗi bó được dán từ các vật sinh bằng một tổng và một thương (@prop:gira-left-adjoint).
- Mỗi topos Grothendieck là topos các bó trên một site nhỏ có các giới hạn hữu hạn và một tôpô dưới chính tắc (@cor:gira-good-site).
- Trên một topos, một hàm tử đến các tập gửi các đối giới hạn đến các giới hạn thì biểu diễn được, và một hàm tử bảo toàn các đối giới hạn thì có một liên hợp phải (@cor:gira-representable, @cor:gira-adjoint). Phạm trù lát cắt trên một bó $F$ là topos các bó trên $\operatorname{el} F$ (@thm:gira-slice).
- Một topos là một topos locale khi các vật dưới cuối của nó sinh. Khi đó nó là topos các bó trên khung $\operatorname{Sub}(1)$ (@thm:gira-localic).
- $\mathsf{Ab}$, $\mathsf{Top}$, $\mathsf{CHaus}$, $\mathsf{FinSet}$, $\mathsf{Pos}$ và $\mathsf{Cat}$ không phải là topos (@prop:gira-non-examples). Với các tổng hữu hạn và không có tập sinh, các điều kiện định nghĩa các tiền topos (@def:gira-pretopos), chẳng hạn $\mathsf{FinSet}$ và $\mathsf{CHaus}$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{C}_{\mathcal{G}}$ | phạm trù con đầy trên một tập sinh $\mathcal{G}$ | @sec:gira-site |
| $J_{\mathcal{G}}$ | tôpô của các sàng toàn cấu đồng thời trên $\mathcal{C}_{\mathcal{G}}$ | @sec:gira-site |
| $\Phi$ | hàm tử $X \mapsto \mathcal{E}(-, X)$ từ một topos vào các bó trên $\mathcal{C}_{\mathcal{G}}$ | @sec:gira-site |
| $L$ | liên hợp trái của $\Phi$, dán một bó từ các vật sinh | @sec:gira-equivalence |
| $\Pi_f$ | tích phụ thuộc theo một ánh xạ $f$, liên hợp phải của phép kéo lùi | @sec:gira-uses |
| $J_F$ | tôpô trên $\operatorname{el} F$ đến từ một tôpô trên site của $F$ | @sec:gira-uses |
| $\mathsf{CHaus}$ | phạm trù các không gian Hausdorff compact | @sec:gira-non-examples |
