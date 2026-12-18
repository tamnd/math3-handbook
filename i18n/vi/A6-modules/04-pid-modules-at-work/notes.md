---
title: Ghi chú
source: content/A6-modules/04-pid-modules-at-work/notes.md
source_hash: "cc515652"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1851, trong một bài báo về việc rút gọn các dạng toàn phương, Hermite đưa một ma trận số nguyên về một dạng tam giác bằng các phép biến đổi hàng unimodular [@hermite1851]. Mười năm sau, khi nghiên cứu các hệ phương trình tuyến tính và các hệ đồng dư trên số nguyên, Smith tìm ra dạng chéo, và ông cho các nhân tử bất biến dưới dạng thương của các ước chung lớn nhất của các định thức con [@smith1861]. Năm 1879, Frobenius chứng minh cùng định lý đó cho các ma trận đa thức và dùng nó để quyết định khi nào hai ma trận đồng dạng [@frobenius1879], đó chính là phương pháp của @sec:pidm-canonical. Năm 1949, Kaplansky đặt câu hỏi trên những vành nào thì mọi ma trận đều có một dạng chéo kiểu này [@kaplansky1949]; các miền iđêan chính nằm trong số đó, nhưng không phải là tất cả.

Năm 1937, Baer chứng minh rằng nhóm tất cả các dãy số nguyên không tự do [@baer1937], và năm 1950 Specker phát hiện rằng các nhóm con đếm được của nó là tự do và các đồng cấu của nó vào $\mathbb{Z}$ chỉ nhìn thấy hữu hạn số hạng [@specker1950].

Nhóm tới hạn bắt nguồn từ vật lý. Năm 1990, Dhar nghiên cứu một mô hình đống cát, trong đó một vị trí có quá nhiều hạt sẽ đổ sang các vị trí kề [@dhar1990]. Ông chứng minh tính chất abel, tìm ra phép thử đốt cháy của @def:pidm-recurrent, và chỉ ra rằng các cấu hình hồi quy lập thành một nhóm có cấp bằng định thức của ma trận Laplace rút gọn. Năm 1999, Biggs đặt tên cho nhóm này, nghiên cứu nó bằng dạng chuẩn Smith, và tính nó cho các đồ thị bánh xe của @exr:pidm-compute [@biggs1999].

## Đi tiếp từ đây

Chương 5 tính tích tenxơ của các nhóm abel từ các nhân tử bất biến của chúng. A7 chứng minh @thm:proj-steinitz cho mọi miền Dedekind, điều này hoàn chỉnh bức tranh của @sec:pidm-beyond, và T2 dùng nó cho các vành số nguyên. D3 chứng minh định lý ma trận-cây, mà mục cuối của chương này nối với nhóm tới hạn.

Trong Mathlib [@mathlib2026], `Module.Basis.SmithNormalForm` và `Submodule.smithNormalForm` cho một cơ sở của một môđun tự do trên một miền iđêan chính thích nghi với một môđun con, đó là nội dung của @thm:snf-smith. `ZMod.chineseRemainder` là đẳng cấu vành của @exr:pidm-lean, và `Matrix.aeval_self_charpoly` là định lý Cayley-Hamilton. Dạng chuẩn Hermite và nhóm tới hạn của một đồ thị chưa có trong Mathlib.

## Sách khác

[@dummitfoote2004, Chapter 12] chứng minh định lý cấu trúc và suy ra từ đó dạng hữu tỉ và dạng Jordan, với nhiều ma trận được tính cụ thể. [@godsil2001, Chapter 14] trình bày bắn chip, các trạng thái hồi quy và nhóm tới hạn của một đồ thị.
