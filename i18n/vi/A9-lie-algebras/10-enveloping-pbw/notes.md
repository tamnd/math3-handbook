---
title: "Ghi chú"
source: content/A9-lie-algebras/10-enveloping-pbw/notes.md
source_hash: "1c13a961"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1900 Poincaré nghiên cứu các phép biến đổi vô cùng bé của một nhóm liên tục. Ông phát biểu rằng các hệ thức đưa mọi đa thức theo chúng về đúng một dạng chuẩn [@poincare1900a]. Các dạng chuẩn của ông là các tensor đối xứng của @exr:pbw-poincare. Năm 1937 Birkhoff và Witt chứng minh định lý cho các đại số Lie trên một trường, không nhắc đến công trình cũ hơn [@tonthattran1999]. Birkhoff viết lại các từ như trong @alg:pbw-rewrite, và ông chứng tỏ rằng hai cách viết lại luôn gặp lại nhau [@birkhoff1937]. Witt dùng các hệ thức giữa các chuyển vị trong nhóm đối xứng. Trong cùng bài báo đó ông nhúng đại số Lie tự do vào đại số kết hợp tự do và tìm ra công thức của Mục 10.6 [@witt1937a]. Cartan và Eilenberg gọi nó là định lý Poincaré-Witt năm 1956, và tên gọi có cả ba người có vẻ xuất phát từ Bourbaki năm 1960 [@tonthattran1999]. Grivel kể chi tiết lịch sử này [@grivel2004].

## Đi tiếp từ đây

Chương 11 dùng cơ sở PBW để dựng các môđun Verma, tức là các thương của $U(L)$ theo các iđêan trái. A10 Đại số đồng điều dùng nó cho đối đồng điều của các đại số Lie.

Trong Mathlib [@mathlib2026] đại số này là `UniversalEnvelopingAlgebra`, với ánh xạ `UniversalEnvelopingAlgebra.ι`. @thm:pbw-universal là `UniversalEnvelopingAlgebra.lift`, với `UniversalEnvelopingAlgebra.ι_comp_lift` và `UniversalEnvelopingAlgebra.lift_unique`. Đại số Lie tự do là `FreeLieAlgebra`, với tính chất phổ dụng `FreeLieAlgebra.lift`. Phần thứ nhất của @thm:pbw-free-envelope là `FreeLieAlgebra.universalEnvelopingEquivFreeAlgebra`. @thm:pbw-theorem, @prop:pbw-witt và @prop:pbw-center-sl2 chưa có trong Mathlib.

## Sách khác

[@humphreys1972, Chapter V] chứng minh định lý PBW trong Mục 17 với cùng tác động lên các đa thức. Sách dùng định lý ấy trong Mục 18 cho các hệ thức Serre. [@jacobson1962, Chapter V] trình bày đại số bao và các đại số Lie tự do trên một trường bất kỳ, kể cả đặc số $p$.
