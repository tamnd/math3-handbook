---
title: "Ghi chú"
source: content/F14-monoidal-categories/09-representation-categories/notes.md
source_hash: "bfe5cf86"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1969, Larson và Sweedler chứng minh định lý cấu trúc cho các môđun Hopf, và dùng nó cho các tích phân của các đại số Hopf hữu hạn chiều [@larsonsweedler1969]. Năm 1976, Radford chứng minh rằng ánh xạ đối cực của một đại số như thế có cấp hữu hạn [@radford1976]. Định lý về $S^2$ trong @sec:rphf-integrals lấy từ hai bài báo của Larson và Radford năm 1988. Bài thứ nhất giả thiết rằng $H$ và $H^*$ nửa đơn [@larsonradford1988]. Bài thứ hai chỉ ra rằng trong đặc số 0, một trong hai điều kiện là đủ [@larsonradford1988b].

Năm 1998, Tambara và Yamagami phân loại các phạm trù monoidal tuyến tính nửa đơn có các vật đơn là các phần tử của một nhóm hữu hạn và thêm một vật $X$ [@tambarayamagami1998]. Ở đây $X \otimes X$ là tổng của các phần tử của nhóm, và nhóm phải là nhóm abel. Đối với nhóm $(\mathbb{Z}/2)^2$ và trường số phức, có bốn phạm trù như thế. Ba trong số đó đến từ các đại số Hopf có số chiều 8: $\mathbb{C}[D_4]$, $\mathbb{C}[Q_8]$ và một đại số của Kac và Paljutkin. Etingof và Gelaki nghiên cứu các nhóm đẳng phạm trù năm 2001 [@etingofgelaki2001].

## Đi tiếp từ đây

Chương 10 tìm lại một nhóm hữu hạn từ các biểu diễn của nó, với tích tensor, phép đổi chỗ và hàm tử quên. Chương 11 làm việc này cho các đại số Hopf giao hoán, và trong chương ấy @thm:rphf-finiteness là một trong những bước đầu tiên. Chương 12 dùng phép bện của @prop:rphf-super.

## Mathlib

Mathlib [@mathlib2026] có các phạm trù biểu diễn `Rep` và `FDRep`, các đặc trưng trong `RepresentationTheory/Character.lean`, định lý Maschke trong `RepresentationTheory/Maschke.lean`, và các lớp `Coalgebra`, `Bialgebra` và `HopfAlgebra`. Chúng tôi không tìm thấy trong Mathlib đối môđun, môđun Hopf, tích phân của đại số Hopf hay R-ma trận. @exr:rphf-lean xây dựng tác động lên một tích tensor.

## Sách khác

Cuốn [@etingof2015] trình bày các phạm trù biểu diễn của đại số Hopf trong Chương 5 và các đại số Hopf tựa tam giác trong Mục 8.3. Cuốn [@montgomery1993] là một tổng quan về đại số của các đại số Hopf trong mười chương, có kèm tài liệu tham khảo cho các chứng minh dài hơn. Cuốn [@kassel1995] trình bày phương trình Yang-Baxter và các R-ma trận phổ dụng trong Phần Hai, và các nút cùng các phạm trù tensor trong Phần Ba.
