---
title: Ghi chú
source: content/F14-monoidal-categories/04-hopf-algebras/notes.md
source_hash: "c1bb34d0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1941, Hopf nghiên cứu các đa tạp đóng có định hướng mang một phép nhân liên tục sao cho các phép nhân trái và các phép nhân phải có bậc khác 0 [@hopf1941]. Ông chứng minh rằng vành đồng điều hữu tỉ của một đa tạp như thế là vành đồng điều của một tích các mặt cầu có số chiều lẻ. Nói theo cách ngày nay, phép nhân của đa tạp cho một phép đối nhân trên đối đồng điều của nó. Năm 1965, Milnor và Moore nghiên cứu cấu trúc của các đại số Hopf phân bậc [@milnormoore1965]. Năm 1969, Larson và Sweedler chứng minh rằng một đại số Hopf hữu hạn chiều có một dạng song tuyến tính kết hợp không suy biến [@larsonsweedler1969], nên nó là một đại số Frobenius. Năm 1971, Taft xây dựng các ví dụ của mình để cho thấy rằng ánh xạ đối cực có thể có bất kỳ cấp chẵn nào từ 4 trở lên [@taft1971]. Trong đó đại số Sweedler là trường hợp nhỏ nhất.

## Đi tiếp từ đây

Chương 9 nói về các môđun và các đối môđun của một đại số Hopf, với các tích tensor và các đối ngẫu của chúng, và chứng minh định lý của Larson và Sweedler. Trong Mục 11.2, các đại số Hopf giao hoán là các hàm trên các lược đồ nhóm afin.

## Mathlib

Mathlib [@mathlib2026] có các lớp `Coalgebra`, `Bialgebra` và `HopfAlgebra`, các vị từ `IsGroupLikeElem` và `Bialgebra.IsPrimitiveElem`, và `MonObj`, `ComonObj`, `BimonObj` và `HopfObj` trong một phạm trù monoidal. Tính độc lập của các phần tử kiểu nhóm là `linearIndepOn_isGroupLikeElem`, và phần 2 của @thm:hpfm-antipode là `HopfAlgebra.antipode_mul_antidistrib`. Việc tìm kiếm tên Taft không cho kết quả nào.

## Sách khác

Montgomery [@montgomery1993] và Kassel [@kassel1995] trình bày các đại số Hopf trên một trường. Joyal và Street [@joyalstreet1991b] liên hệ chúng với các phạm trù monoidal. Heunen và Vicary [@heunenvicary2019] dùng các vị nhóm Frobenius và hình vẽ của chúng trong lý thuyết lượng tử.
