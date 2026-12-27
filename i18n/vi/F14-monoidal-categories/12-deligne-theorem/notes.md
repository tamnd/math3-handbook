---
title: "Ghi chú"
source: content/F14-monoidal-categories/12-deligne-theorem/notes.md
source_hash: "65ba5da8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Deligne đặc trưng các phạm trù mà trong đó mỗi vật có một lũy thừa ngoài bằng $0$ vào năm 1990 [@deligne1990] và các phạm trù có tăng trưởng vừa phải vào năm 2002 [@deligne2002]. Berele và Regev [@berelleregev1987] tìm ra những hàm tử Schur nào triệt tiêu một siêu không gian. Chứng minh bằng các nội dung và các phần tử Jucys-Murphy đi theo ý tưởng của Okounkov và Vershik [@okounkovvershik1996], hai người đã dựng các biểu diễn của mọi $S_n$ từ các giá trị riêng trong @exr:dlgn-jucys-murphy. Deligne định nghĩa $\operatorname{Rep}(S_t)$ trong [@deligne2007], còn Comes và Ostrik [@comesostrik2011] tìm ra các khối của nó với $t$ là số tự nhiên. Barrett và Westbury [@barrettwestbury1999] nghiên cứu thương theo các cấu xạ không đáng kể cho các phạm trù cầu, còn Etingof và Ostrik [@etingofostrik2021] nghiên cứu dạng tổng quát của nó.

Cận $\sqrt{n!}$ và sự tăng trưởng của các phạm trù hợp nhất có trong [@deligne2002, 1.20 và Bổ đề 4.8]. Cơ sở $x_\pi$ của @thm:dlgn-partition-functor có trong [@deligne2007, Mục 2].

## Đi tiếp từ đây

Cuốn F25 có các phạm trù tensor không có phép đối xứng và các quy tắc hợp nhất của chúng. A8 có các biểu diễn của các nhóm đối xứng mà ta đã dùng.

## Mathlib

Mathlib [@mathlib2026] có các biểu đồ Young, các kiểu chu trình, vết của các ánh xạ tuyến tính và bao Karoubi. Ta không tìm thấy ở đó các hàm tử Schur của một phạm trù đối xứng, phạm trù phân hoạch hay các cấu xạ không đáng kể.

## Sách khác

Cuốn [@etingof2015] chứng minh @cor:dlgn-fusion trong Mục 9.9. Mục 9.11 phát biểu định lý Deligne và dẫn bài báo của ông cho phần chứng minh. Mục 9.12 có $\operatorname{Rep}(S_t)$ và các phạm trù tương tự cho các nhóm khác.
