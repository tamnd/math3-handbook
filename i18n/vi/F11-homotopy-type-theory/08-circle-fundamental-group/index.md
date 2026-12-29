---
title: "Nhóm cơ bản của đường tròn"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/index.md
source_hash: "83aad225"
translator: agent
reviewed_by: ""
---

Kiểu đường tròn có một điểm và một vòng. Chương này chứng minh rằng các vòng của nó chính là các số nguyên. Mỗi vòng quay một số lần quanh đường tròn, và hai vòng có cùng số lần quay thì bằng nhau. Chứng minh dựng một họ kiểu trên đường tròn với thớ là $\mathbb{Z}$, và cho vòng tác động lên thớ bằng hàm liền sau. Khi đó một đường được nâng lên thành một chuyến đi trên các số nguyên, và điểm cuối của chuyến đi là số vòng quấn của đường. Từ đó ta có các nhóm đồng luân của đường tròn, các ánh xạ từ đường tròn tới chính nó, và các vòng của một bó đường tròn. @fig:scir-spiral vẽ họ này thành một đường xoắn ốc nằm trên đường tròn.

::: figure fig:scir-spiral {fig=f11-scir-spiral width=0.9}
Phủ phổ dụng của đường tròn, vẽ thành một đường xoắn ốc. Ở phía trên điểm $\mathrm{base}$, thớ là cột các số nguyên. Đi một lượt quanh đường tròn đưa một điểm của thớ lên một tầng. Một vòng được nâng lên thành một đường trên đường xoắn ốc, và tầng mà đường nâng kết thúc là số vòng quấn của vòng đó.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa các nhóm đồng luân của một kiểu có điểm gốc, và tính chúng cho một tập hợp và cho một $1$-kiểu;
- dựng phủ phổ dụng của đường tròn nhờ tính đơn trị, và chứng minh rằng không gian toàn phần của nó co rút được;
- chứng minh $\Omega(S^1, \mathrm{base}) \simeq \mathbb{Z}$ bằng phương pháp mã hóa và giải mã, và tính số vòng quấn của một vòng;
- tính các nhóm đồng luân của đường tròn, và phân loại các ánh xạ từ đường tròn tới chính nó theo bậc của chúng;
- mô tả các vòng của một bó đường tròn bằng các từ rút gọn;
- so sánh chứng minh này với chứng minh bằng không gian phủ của G5, và nói điều gì còn mở.

## Kiến thức cần có

Bạn cần Chương 2: các kiểu có điểm gốc và các không gian vòng (@def:pths-pointed, @def:pths-loops), phép vận chuyển (@prop:pths-transport-laws, @thm:pths-transport-paths) và [[encode-decode-method|phương pháp mã hóa và giải mã]] (@def:pths-codes, @lem:pths-encode-decode). Bạn cần Chương 3: các tương đương trên các đường (@thm:eqvt-ap-equivalence) và định lý cơ bản về kiểu đồng nhất (@thm:eqvt-fundamental-identity). Bạn cần Chương 4: [[univalence-axiom|tiên đề đơn trị]], phép vận chuyển dọc theo $\mathrm{ua}$ (@lem:uafe-transport-ua) và tương đương liền sau (@ex:eqvt-successor). Bạn cần Chương 5: các tập hợp và định lý Hedberg (@thm:ntyp-hedberg). Bạn cần Chương 6: [[circle-type|kiểu đường tròn]] và các ánh xạ đi ra từ nó (@thm:hits-circle-universal), các bộ đối cân bằng (@prop:hits-coequalizer-universal), các phép treo (@thm:hits-circle-suspension) và các họ $P_{(X, e)}$ của [[flattening-lemma|bổ đề làm phẳng]] (@cor:hits-flattening-circle). Bạn cần Chương 7: các phép chặt cụt (@def:trnc-n, @thm:trnc-paths). Từ G5, bạn cần nhóm cơ bản của đường tròn trong tôpô (@thm:fgrp-circle) để so sánh, và không chứng minh nào dùng đến nó.
