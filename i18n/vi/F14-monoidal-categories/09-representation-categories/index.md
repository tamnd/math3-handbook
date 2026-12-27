---
title: "Phạm trù biểu diễn của nhóm và đại số Hopf"
source: content/F14-monoidal-categories/09-representation-categories/index.md
source_hash: "69eeb37c"
translator: agent
reviewed_by: ""
---

Tám phép đối xứng của một hình vuông tạo thành một nhóm, và tám quaternion $\pm 1, \pm i, \pm j, \pm k$ cũng vậy. Hai nhóm này không đẳng cấu. Nhưng nếu viết ra các đặc trưng của những biểu diễn bất khả quy của chúng, bạn sẽ nhận được cùng một bảng hai lần.

::: figure fig:rphf-d4-q8 {fig=f14-rphf-d4-q8 width=0.95}
Một bảng đặc trưng với hai nhóm. Bên trái: các cột là năm lớp liên hợp, với tên của chúng trong $D_4$ và trong $Q_8$, còn các hàng là các đặc trưng bất khả quy. Bên phải: các mũi tên đưa mỗi lớp đến lớp chứa các bình phương của nó. Hai nhóm có cùng một bảng, nhưng các mũi tên của nhóm này khác các mũi tên của nhóm kia.
:::

Ta có thể cộng và nhân các biểu diễn, và giữa các biểu diễn có các ánh xạ. Vì thế các biểu diễn của một nhóm tạo thành một phạm trù monoidal. Phạm trù này biết được bao nhiêu về nhóm? Câu trả lời phụ thuộc vào cấu trúc mà ta giữ lại: chỉ phạm trù, thêm tích tensor của nó, hay thêm cả phép đổi chỗ $V \otimes W \to W \otimes V$. Phép đổi chỗ phân biệt được hai nhóm trong hình.

Một đại số Hopf cũng có một phạm trù các môđun với tích tensor. Ở đây ta thấy được mỗi phần của cấu trúc đến từ đâu. Phép đối nhân cho ta tích tensor, ánh xạ đối cực cho ta các vật đối ngẫu, và một phần tử của $H \otimes H$ cho ta một phép bện. Tổng của tất cả các phần tử của một nhóm trở thành một *tích phân*, và tích phân quyết định các môđun của một đại số Hopf hữu hạn chiều có nửa đơn hay không, như trong định lý Maschke.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích vì sao các cấu trúc monoidal trên các môđun của một đại số chính là các phép đối nhân, và tính toán với tích tensor và đối ngẫu của các môđun;
- chuyển qua lại giữa môđun và đối môđun, và tìm các hệ số ma trận của một đối môđun;
- phân tích các lũy thừa tensor của một biểu diễn bằng vành biểu diễn;
- phân biệt $D_4$ và $Q_8$ bằng dấu của phép đổi chỗ trên một tensor bất biến;
- tìm các tích phân của một đại số Hopf, và dùng các tích phân ấy để xác định đại số đó có nửa đơn hay không;
- kiểm tra một phần tử là R-ma trận phổ dụng, và viết ra phép bện mà phần tử ấy cho.

## Kiến thức cần có

Từ tập sách này bạn cần đại số Hopf (@def:hpfm-hopf-algebra, @thm:hpfm-antipode, @thm:hpfm-taft), phép bện (@eq:brcr-hexagons) và đối ngẫu (@def:rgpv-dual). Từ A8 ta dùng định lý Maschke (@thm:msk-maschke), bảng đặc trưng (@thm:chor-basis) và chỉ số Frobenius-Schur (@thm:fsi-indicator). Từ A6 ta dùng các đại số [[semisimple-ring|nửa đơn]] (@thm:ssm-equivalent). Mục cuối dành cho bạn đọc đã biết A9.
