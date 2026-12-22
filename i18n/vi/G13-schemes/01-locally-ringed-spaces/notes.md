---
title: "Ghi chú"
source: content/G13-schemes/01-locally-ringed-spaces/notes.md
source_hash: "971b686d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leray đưa ra các bó vào năm 1946, trong những bài báo ngắn về đồng điều của một ánh xạ liên tục [@leray1946]. Các bó của ông gán một môđun cho mỗi tập đóng của một không gian. Trong một bài báo cáo năm 1951, Cartan định nghĩa một bó bằng các thớ của nó. Đó là một không gian cùng với một phép chiếu xuống đáy, và phép chiếu này là một phép đồng phôi địa phương. Ông cho rằng dạng này của định nghĩa là của Lazard [@cartan1951].

Serre đưa các bó vào hình học đại số vào năm 1955 [@serre1955]. Trong bài báo của ông, một đa tạp đại số là một không gian với một bó các hàm có giá trị trong một trường đóng đại số, được dán từ các mảnh afin. Grothendieck giữ lại không gian và bó, và bỏ đi điều kiện rằng các lát cắt là các hàm có giá trị trong cùng một trường [@grothendieck1960]. Chương mở đầu của cuốn sách của ông có các bó trên một cơ sở, phép dán các bó và các không gian vành.

Gelfand và Kolmogorov chứng minh vào năm 1939 rằng một không gian compact Hausdorff được xác định bởi vành các hàm liên tục của nó [@gelfandkolmogorov1939]. Bạn chứng minh điều này trong @exr:lrs-gelfand, ở đó các điểm trở lại dưới dạng các iđêan tối đại.

## Đi tiếp từ đây

Chương 2 định nghĩa một bó vành trên phổ của một vành bằng @thm:lrs-basis, và ở đó $X_f$ là tập mở cơ bản $D(f)$. Chương 3 định nghĩa các lược đồ và dán chúng bằng @thm:lrs-glue-spaces. Các phân thớ đường của Chương 9 được dán bằng các phần tử khả nghịch, như bó của @ex:lrs-twisted được dán bằng các dấu. Chương 12 mô tả một lược đồ bằng các cấu xạ đi vào nó, và chương này bắt đầu từ @prop:lrs-glue-morphisms.

Một ảnh trực tiếp có thể mất tính khớp ở bên phải (@ex:lrs-not-exact). Tập A10 đo phần mất đi này bằng các nhóm đối đồng điều của một bó, và ở đó các bó nhão của @exr:lrs-flasque không có đối đồng điều bậc cao.

Trong Mathlib [@mathlib2026], một bó trên một không gian là `TopCat.Sheaf`, và các thớ của nó là `TopCat.Presheaf.stalk`. Các không gian của chương này là `AlgebraicGeometry.RingedSpace` và `AlgebraicGeometry.LocallyRingedSpace`, còn tập mở $X_f$ là `AlgebraicGeometry.RingedSpace.basicOpen`. Điều kiện đối với một đồng cấu vành là `IsLocalHom`.

## Sách khác

Hartshorne bàn về các bó trong Chương II, Mục 1, và về các không gian vành địa phương ở đầu Mục 2 của ông [@hartshorne1977]. Vakil dành cho các bó Chương 2 của mình, với nhiều bài tập nhỏ [@vakil2025]. Görtz và Wedhorn bàn về các bó và các không gian vành địa phương trong Chương 2 của họ, cùng với phổ của một vành [@gortzwedhorn2010]. Chương “Sheaves on Spaces” của Stacks Project có các chứng minh đầy đủ, kể cả cho một cơ sở không đóng đối với các giao hữu hạn (thẻ 009H) [@stacksproject2026].
