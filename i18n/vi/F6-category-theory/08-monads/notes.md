---
title: Ghi chú
source: content/F6-category-theory/08-monads/notes.md
source_hash: "bbc0abd8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Godement dùng một đơn tử trong cuốn sách của ông về bó, dưới tên gọi “cấu trúc chuẩn”, để dựng các phép giải của bó [@godement1958]. Năm 1961, Huber chỉ ra rằng mỗi phép liên hợp cho một đơn tử. Năm 1965, Eilenberg và Moore [@eilenbergmoore1965] và Kleisli [@kleisli1965] chứng minh độc lập với nhau rằng mọi đơn tử đều đến từ một phép liên hợp. Eilenberg và Moore dùng các đại số, còn Kleisli dùng các đại số tự do. Tên gọi “bộ ba” cho đơn tử phổ biến cho đến những năm 1980, và một số tác giả vẫn còn dùng nó.

Beck chứng minh định lý đơn tử trong luận án năm 1967 của ông [@beck1967], một luận án được lưu hành hàng chục năm trước khi được in. Manes tìm ra đơn tử siêu lọc và chứng minh rằng các đại số của nó là các không gian Hausdorff compact [@manes1969]. Vậy các không gian Hausdorff compact là các đại số của một đơn tử trên $\mathsf{Set}$, dù không có chặn nào trên số ngôi của các phép toán của chúng là đủ. Moggi đề xuất đơn tử làm mô hình cho các chương trình có hiệu ứng [@moggi1991], và Wadler biến chúng thành một phương pháp của lập trình hàm [@wadler1995]. Ngay sau đó Haskell đưa vào lớp `Monad`, và Lean lấy nó từ Haskell.

## Đi tiếp từ đây

Chương 9 nghiên cứu các phạm trù cộng tính và các phạm trù abel, nơi các bộ đối cân bằng của chương này trở thành các đối hạt nhân. Chương 10 chỉ ra rằng một đơn tử là một vật vị nhóm trong phạm trù các tự hàm tử, với phép hợp thành làm phép nhân, và điều này làm chính xác phép tương tự của @sec:mnd-examples. Các đại số trên một đơn tử trên $\mathsf{Set}$ cũng cho các đa tạp của đại số phổ dụng: nhóm, vành và môđun, như @prop:mnd-grp-monadic chỉ ra.

Gói `monad` kiểm tra các luật của một đơn tử trên các tập hữu hạn bằng @alg:mnd-laws và hợp thành các cấu xạ Kleisli bằng @alg:mnd-kleisli. Nó liệt kê các đại số của một đơn tử trên một tập hữu hạn bằng @alg:mnd-algebras, và các siêu lọc của một tập hữu hạn bằng @alg:mnd-ultrafilter. Các phép thử của nó kiểm tra các đơn tử maybe, tập lũy thừa và tác động nhóm. Chúng tìm ra $4$ cấu trúc vị nhóm trên một tập $2$ phần tử dưới dạng các đại số danh sách, gồm $2$ cấu trúc sai khác đẳng cấu. Chúng cũng kiểm tra một hợp thành Kleisli của các ánh xạ bộ phận trên một tập $4$ phần tử, $3$ siêu lọc của một tập $3$ phần tử và một chương trình trong đơn tử trạng thái.

## Mathlib

Trong Mathlib [@mathlib2026], một đơn tử là `CategoryTheory.Monad`, với các trường `η` và `μ` và các luật `assoc`, `left_unit` và `right_unit`, và một đối đơn tử là `CategoryTheory.Comonad`. @thm:mnd-from-adjunction là `Adjunction.toMonad` và `Adjunction.toComonad`. Một đại số là `Monad.Algebra` và các cấu xạ của nó là `Monad.Algebra.Hom`. Phép liên hợp của @thm:mnd-eilenberg-moore là `Monad.adj`, giữa `Monad.free` và `Monad.forget`. Phạm trù Kleisli là `CategoryTheory.Kleisli`, với phép liên hợp `Kleisli.Adjunction.adj`. Hàm tử so sánh là `Monad.comparison`, và một hàm tử đơn tử là lớp `MonadicRightAdjoint`. @thm:mnd-beck là `Monad.monadicOfCreatesGSplitCoequalizers`, với chiều ngược lại là `Monad.createsGSplitCoequalizersOfMonadic`. Một bộ đối cân bằng chẻ là `CategoryTheory.IsSplitCoequalizer`.

## Sách khác

[@maclane1998, Chapter VI] trình bày đơn tử, đại số, hàm tử so sánh và định lý Beck, và chứng minh rằng các không gian Hausdorff compact có tính đơn tử trên tập. [@riehl2016, Chapter 5] đưa ra nhiều ví dụ và một chứng minh của định lý đơn tử với các bước giống như @thm:mnd-beck.
