---
title: Ghi chú
source: content/A4-rings/08-modules/notes.md
source_hash: "64888b8e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Công trình năm 1877 của Dedekind về các số nguyên đại số làm việc với môđun cũng như với iđêan [@dedekind1996]. Với ông, một môđun là một tập các số phức đóng với phép cộng và phép trừ, tức là một môđun trên $\mathbb{Z}$ theo ngôn ngữ của chương này. Chương đầu tiên của công trình gom các định lý bổ trợ về các môđun này, và các chương sau dùng chúng để nghiên cứu các iđêan của một vành các số nguyên đại số.

Noether đặt môđun làm nền tảng của lý thuyết iđêan [@noether1927]. Bà lấy một môđun với một tập các toán tử tác động lên nó, và chứng minh các định lý đẳng cấu một lần trong khung đó. Khi đó các iđêan của một vành là các môđun con của vành với chính vành đóng vai trò các toán tử. Đây là quan điểm của @thm:modh-isomorphism-theorems, trong đó các định lý cho nhóm và cho vành là các trường hợp riêng.

## Vành không giao hoán

Trên một vành $R$ không giao hoán có hai loại môđun. Một môđun trái có tích $rm$ với $(rs)m = r(sm)$, và một môđun phải có tích $mr$ với $m(rs) = (mr)s$. Các định nghĩa môđun con, thương, tổng trực tiếp và môđun tự do chuyển sang cho mỗi loại, và các định lý đẳng cấu cùng bổ đề chẻ ra cũng vậy, với cùng chứng minh.

Có ba điều thay đổi. Thứ nhất, $\operatorname{Hom}_R(M, N)$ chỉ là một nhóm abel: ánh xạ $r\varphi$ không nhất thiết là một đồng cấu, theo @pit:modh-noncommutative. Thứ hai, hạng của một môđun tự do không nhất thiết duy nhất: có những vành với $R \cong R^2$ như các môđun trái, và chứng minh của @thm:modh-rank thất bại vì $R/\mathfrak{m}$ không nhất thiết là một trường. Thứ ba, định thức cần một vành giao hoán, nên phép kiểm tra ma trận khả nghịch của @prop:modh-free-matrices không có bản tương tự trực tiếp.

## Đi tiếp từ đây

Chương 9 chứng minh rằng một môđun con của $R^n$ là tự do khi $R$ là một miền iđêan chính, và đưa mọi ma trận trình bày trên một vành như vậy về dạng chuẩn Smith. Điều này cho định lý cấu trúc của các môđun hữu hạn sinh trên một miền iđêan chính. Trên $\mathbb{Z}$ nó là định lý cấu trúc của các nhóm abel trong A3. Chương 10 áp dụng nó trên $F[x]$ cho $V_T$, với trình bày $xI - A$ của @prop:modh-operator-presentation, và thu lại dạng hữu tỉ và dạng Jordan của A2. Chương 11 nghiên cứu các vành Noether, trên đó mọi môđun con của một môđun hữu hạn sinh đều hữu hạn sinh. @exr:modh-not-finitely-generated chỉ ra rằng không phải vành nào cũng là vành Noether. A6 Môđun nghiên cứu môđun trên các vành không giao hoán, và A7 Đại số giao hoán tiếp tục với địa phương hóa và tích tensor.

## Sách khác

[@dummitfoote2004, Chapter 10] trình bày cùng nội dung. Mục 10.1 định nghĩa môđun, Mục 10.2 đồng cấu và thương, Mục 10.3 phần tử sinh, tổng trực tiếp và môđun tự do, và Mục 10.4 tích tensor. Mục 10.5 bàn về dãy khớp và các môđun xạ ảnh, nội xạ và phẳng, và đó là phần đọc thêm cho @exr:modh-projective.
