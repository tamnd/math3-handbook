---
title: Ghi chú
source: content/F6-category-theory/10-monoidal-closed/notes.md
source_hash: "65da54ef"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bénabou định nghĩa các phạm trù có một phép nhân năm 1963. Cùng năm đó, Mac Lane phát biểu ngũ giác và các lục giác và chứng minh rằng chúng kéo theo mọi biểu đồ khác [@maclane1963natural]. Năm 1964, Kelly chỉ ra rằng một số tiên đề của Mac Lane suy ra từ các tiên đề còn lại, và chỉ còn lại ngũ giác và tam giác của @def:mcc-monoidal.

Eilenberg và Kelly định nghĩa các phạm trù đóng năm 1966, với hom trong là một hàm tử hai biến [@eilenbergkelly1966]. Lawvere đặt các hàm tử liên hợp làm nền tảng của logic, và ông đọc lũy thừa của một phạm trù đóng Descartes như phép kéo theo [@lawvere1969]. Trong những năm tiếp theo, Lambek chỉ ra rằng phép tính $\lambda$ có kiểu và các phạm trù đóng Descartes mô tả cùng một thứ, và cuốn sách của ông viết cùng Scott trình bày đầy đủ câu chuyện này [@lambek1986].

## Đi tiếp từ đây

Tập F14 phát triển các phạm trù monoidal: biểu đồ dây, đại số Hopf như các vật vị nhóm, phép bện từ các nhóm bện, và phạm trù làm giàu. Chương 12 quay lại các tiền bó, trên các tập mở của một không gian. Tập F10 nghiên cứu các topos, vốn là đóng Descartes. Tập A6 chứng minh cấu trúc đóng của các môđun trên một vành giao hoán, tức phép liên hợp tensor-Hom.

Gói `monoidal` cài đặt @alg:mcc-kronecker, @alg:mcc-pentagon và @alg:mcc-curry. Các phép thử của nó kiểm tra phép đổi chỗ của $\mathbb{Q}^2 \otimes \mathbb{Q}^3$, ngũ giác trên các số chiều $1$, $2$, $2$ và $3$, và $81$ ánh xạ từ một tập $4$ phần tử tới một tập $3$ phần tử.

## Mathlib

Trong Mathlib [@mathlib2026], một phạm trù monoidal là lớp `MonoidalCategory`, với `tensorObj`, `tensorUnit`, `associator`, `leftUnitor` và `rightUnitor`. Các tiên đề là `MonoidalCategory.pentagon` và `MonoidalCategory.triangle`. Định lý nhất quán nằm trong phạm trù monoidal tự do `FreeMonoidalCategory`, nơi `FreeMonoidalCategory.subsingleton_hom` nói rằng có nhiều nhất một cấu xạ giữa hai từ. Hàm tử monoidal lỏng và hàm tử monoidal mạnh là `Functor.LaxMonoidal` và `Functor.Monoidal`.

Các phạm trù bện và đối xứng là `BraidedCategory` và `SymmetricCategory`. Một vật vị nhóm là `MonObj`, và @thm:mcc-endofunctor-monads là `Monad.monadMonEquiv`. Một phạm trù monoidal đóng là `MonoidalClosed`, với `ihom`, `ihom.adjunction` và `ihom.ev`. Các không gian vectơ của @thm:mcc-vect-closed cho `ModuleCat.monoidalClosedHomEquiv`.

Mathlib không có lớp riêng cho phạm trù đóng Descartes. Nó dùng `CartesianMonoidalCategory`, cấu trúc monoidal của các tích, cùng với `MonoidalClosed`, và một vật có lũy thừa là `Closed`. Các thể hiện là `Cat.cartesianClosed`, cấu trúc đóng của `Type`, và `FunctorToTypes.monoidalClosed` cho @thm:mcc-presheaf-ccc. Tính phân phối là `isMonoidalDistrib.of_symmetric_monoidal_closed`.

## Sách khác

[@maclane1998, Chapters VII and XI] trình bày các phạm trù monoidal, tính nhất quán, các vật vị nhóm và các phạm trù đóng. [@lambek1986, Part I] chứng minh sự tương đương giữa các phép tính $\lambda$ có kiểu và các phạm trù đóng Descartes.
