---
title: "Đối đồng điều và định lý hệ số phổ dụng"
source: content/G5-algebraic-topology/09-cohomology/index.md
source_hash: "f85dfa84"
translator: agent
reviewed_by: ""
---

Hãy đặt một số lên mỗi cạnh của một đồ thị, sao cho các số có tổng bằng $0$ quanh mỗi tam giác. Mỗi số có phải là hiệu của hai giá trị tại hai đầu cạnh của nó không? Trên một đĩa, câu trả lời là có. Trên một hình vành khăn, câu trả lời có thể là không, vì cái lỗ (@fig:coh-opening). Những hàm như vậy trên các xích của một không gian cho các nhóm đối đồng điều của nó, chủ đề của chương này.

::: figure fig:coh-opening {fig=g5-coh-opening width=0.7}
Một hàm $f$ trên mười hai cạnh của hình vành khăn $\mathcal{K}$. Mỗi cạnh hướng từ đỉnh nhỏ hơn tới đỉnh lớn hơn của nó. Quanh mỗi tam giác trong sáu tam giác, các giá trị có tổng bằng $0$, với dấu $-1$ cho mỗi cạnh được đi ngược chiều mũi tên của nó. Quanh tam giác trong $3, 4, 5$, chúng có tổng bằng $-1$.
:::

Đối đồng điều được dựng từ cùng các xích như đồng điều, nhờ hàm tử $\operatorname{Hom}(\cdot, G)$. Định lý hệ số phổ dụng tính $H^n(X; G)$ từ $\operatorname{Hom}(H_n(X), G)$ và $\operatorname{Ext}(H_{n-1}(X), G)$. Một lớp bậc $1$ là một ánh xạ vào đường tròn, và Chương 10 nhân các lớp với nhau thành một vành.

Các Mục 9.1 đến 9.3 dựng các đối xích, tích tensor, $\operatorname{Ext}$ và $\operatorname{Tor}$. Mục 9.4 định nghĩa đối đồng điều kỳ dị, Mục 9.5 chứng minh các định lý hệ số phổ dụng và Mục 9.6 tính các ví dụ. Mục 9.7 phân loại các ánh xạ vào đường tròn, và Mục 9.8 liên kết điều này với F6.

## Mục tiêu

Sau chương này, bạn có thể:

- tính các đối xích, các đối biên và đối đồng điều đơn hình từ các ma trận biên chuyển vị;
- tính tích tensor, $\operatorname{Hom}$, $\operatorname{Ext}$ và $\operatorname{Tor}$ của các nhóm abel hữu hạn sinh;
- định nghĩa đối đồng điều kỳ dị và dùng các dãy khớp dài, phép cắt bỏ và dãy Mayer-Vietoris của nó;
- phát biểu và chứng minh các định lý hệ số phổ dụng cho đối đồng điều và cho đồng điều, và dùng chúng để chuyển giữa các hệ số;
- tính đối đồng điều của các mặt cầu, các mặt, các không gian xạ ảnh và các không gian thấu kính, bằng tay và bằng gói Go `cohomology`;
- mô tả các ánh xạ từ một phức CW vào đường tròn, sai khác đồng luân, bằng $H^1(X; \mathbb{Z})$.

## Kiến thức cần có

Bạn cần các phức xích và đồng điều kỳ dị từ Chương 6 (@def:shom-chain-complex, @prop:shom-prism, @thm:shom-hurewicz, @prop:shom-rp2). Từ Chương 7 bạn cần dãy khớp dài, các xích nhỏ và dãy Mayer-Vietoris (@thm:exc-long-exact, @prop:exc-small-chains, @thm:exc-mayer-vietoris), và từ Chương 8 bạn cần đồng điều tế bào (@thm:cell-cellular-singular). Từ các Chương 2 đến 4 bạn cần bậc của một vòng, các cây tối đại và tiêu chuẩn nâng (@def:fgrp-loop-degree, @thm:svk-graph-free, @thm:covr-lifting-criterion). Từ A2 bạn cần [[tensor-product|tích tensor]] (@def:tp-tensor-product) và [[zorns-lemma|bổ đề Zorn]] (@thm:fld-zorn). Từ A3 và A4 bạn cần các [[free-abelian-group|nhóm abel tự do]], định lý cấu trúc (@thm:fab-structure), các [[split-exact-sequence|dãy khớp chẻ ra]] (@thm:modh-split) và dạng chuẩn Smith (@thm:snf-smith).
