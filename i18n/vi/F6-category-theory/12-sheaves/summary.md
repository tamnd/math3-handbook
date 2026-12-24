---
title: Tóm tắt
source: content/F6-category-theory/12-sheaves/summary.md
source_hash: "74037f80"
translator: agent
reviewed_by: ""
---

- Một tiền bó trên một không gian $X$ là một hàm tử trên phạm trù đối của phạm trù $\mathsf{Open}(X)$ các tập mở, với các lát cắt $F(U)$ và các ánh xạ thu hẹp $s \mapsto s|_V$ (@def:shv-presheaf).
- Một bó là một tiền bó có tính địa phương và tính dán với mỗi phủ (@def:shv-sheaf), tức là có một bộ cân bằng với mỗi phủ (@thm:shv-equalizer). Các ánh xạ liên tục, các hàm khả vi và các lát cắt của một ánh xạ tạo thành bó (@prop:shv-continuous). Các hàm bị chặn và các hằng thì không, và tiền bó hằng là một bó đúng khi các tập mở khác rỗng đều liên thông (@prop:shv-constant-connected).
- Các bó trên một không gian rời rạc là các họ tập hợp (@prop:shv-discrete), và các bó trên không gian Sierpiński là các ánh xạ giữa các tập (@prop:shv-sierpinski). Các bó trên một không gian hữu hạn được xác định bởi các giá trị của chúng trên các tập mở nhỏ nhất $U_x$ (@prop:shv-finite).
- Thớ $F_x$ là đối giới hạn lọc của các tập $F(U)$ trên các tập mở quanh $x$, và các phần tử của nó là các mầm (@def:shv-stalk). Trong một bó, các mầm xác định các lát cắt (@prop:shv-germs-equal), và một cấu xạ bó là một đẳng cấu đúng khi nó là đẳng cấu trên các thớ (@thm:shv-stalks-iso).
- Không gian étalé $\operatorname{Et}(F)$ là một phép đồng phôi địa phương trên $X$ (@def:shv-etale), và bó tương đương với phép đồng phôi địa phương (@thm:shv-etale-equivalence). Bó hằng $\underline{A}$ gồm các hàm hằng địa phương (@def:shv-constant), và đường xoắn ốc trên đường tròn cho một bó hằng địa phương không phải là bó hằng.
- Bó hóa $F^{\#}$ gồm các lát cắt liên tục của $\operatorname{Et}(F)$, bảo toàn các thớ, và biến các bó thành một phạm trù con phản xạ (@thm:shv-sheafification). Nó biến $P_A$ thành $\underline{A}$ (@prop:shv-constant).
- Các bó nhóm abel tạo thành một phạm trù abel, với hạt nhân tính theo từng lát cắt và đối hạt nhân được bó hóa (@thm:shv-abelian). Hàm mũ là toàn ánh trên các thớ nhưng không là toàn ánh trên các lát cắt toàn cục (@prop:shv-exponential).
- Một ánh xạ liên tục $f$ cho ảnh trực tiếp $f_\ast$ và ảnh ngược $f^{-1}$ (@def:shv-images), với $f^{-1} \dashv f_\ast$ (@thm:shv-image-adjunction). Lát cắt toàn cục, bó hằng, thớ và bó chọc trời là các trường hợp riêng.
- Gói `sheaf` kiểm tra điều kiện bó trên mọi phủ (@alg:shv-check) và bó hóa trên các không gian hữu hạn (@alg:shv-sheafify).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{Open}(X)$ | phạm trù các tập mở của một không gian $X$, với một cấu xạ từ $U$ đến $V$ khi $U$ chứa trong $V$ | @sec:shv-presheaves |
| $s\vert_V$ | thu hẹp của một lát cắt $s$ của một tiền bó về một tập mở $V$ | @sec:shv-presheaves |
| $\mathsf{PSh}(X)$ | phạm trù các tiền bó tập hợp trên một không gian $X$ | @sec:shv-presheaves |
| $\mathsf{Sh}(X)$ | phạm trù các bó tập hợp trên một không gian $X$ | @sec:shv-sheaves |
| $F_x$ | thớ của một tiền bó $F$ tại một điểm $x$, đối giới hạn của các tập $F(U)$ trên các tập mở $U$ chứa $x$ | @sec:shv-stalks |
| $[s]_x$ | mầm tại một điểm $x$ của một lát cắt $s$ của một tiền bó | @sec:shv-stalks |
| $\operatorname{Et}(F)$ | không gian étalé của một tiền bó $F$, hợp rời của các thớ của nó với tôpô sinh bởi các lát cắt | @sec:shv-etale |
| $F^{\#}$ | bó hóa của một tiền bó $F$ | @sec:shv-sheafification |
| $\underline{A}$ | bó hằng với giá trị $A$, gồm các hàm hằng địa phương đến $A$ | @sec:shv-etale |
| $x_\ast A$ | bó chọc trời tại một điểm $x$ với giá trị $A$ | @sec:shv-sheafification |
| $f_\ast F$ | ảnh trực tiếp của một bó $F$ dọc theo một ánh xạ liên tục $f$, với các lát cắt $F(f^{-1}(V))$ trên $V$ | @sec:shv-images |
| $f^{-1} G$ | ảnh ngược của một bó $G$ dọc theo một ánh xạ liên tục $f$ | @sec:shv-images |
