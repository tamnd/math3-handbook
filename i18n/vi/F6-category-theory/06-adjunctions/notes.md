---
title: Ghi chú
source: content/F6-category-theory/06-adjunctions/notes.md
source_hash: "80d78dab"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kan đưa ra các hàm tử liên hợp năm 1958 [@kan1958]. Ví dụ chính của ông là cặp gồm tích tensor và Hom của các nhóm abel, như trong @exr:adj-kan, và ông mô tả giới hạn và đối giới hạn như các liên hợp của hàm tử đường chéo. Nhóm tự do, môđun tự do và abel hóa đã có từ trước, nhưng mỗi cái có tính chất phổ dụng riêng. Định nghĩa của Kan cho thấy tất cả chúng có chung một dạng.

Liên thông Galois có trước phép liên hợp. Ore đặt tên cho chúng năm 1944 và nghiên cứu các toán tử bao đóng và các phần tử đóng mà chúng cho [@ore1944]. Tương ứng của lý thuyết Galois giữa các nhóm con và các trường trung gian là ví dụ đầu tiên, và phép đối cực của một quan hệ trong @exr:adj-polarity là dạng tổng quát. Birkhoff dùng các phép đối cực để xây dựng các dàn đầy đủ trong cùng những năm đó.

Lawvere lập luận rằng tính liên hợp là một khái niệm cơ bản của nền tảng toán học [@lawvere1969]. Ông đọc các lượng từ $\exists$ và $\forall$ như liên hợp trái và liên hợp phải của phép thế, như trong @exr:adj-lawvere, và ông cũng mô tả tiên đề tách của lý thuyết tập hợp bằng một phép liên hợp. Freyd chứng minh định lý hàm tử liên hợp tổng quát trong cuốn sách của ông về phạm trù abel [@freyd1964]. Ông cũng chỉ ra rằng một số phạm trù tự nhiên không có hàm tử trung thành nào đến $\mathsf{Set}$ [@freyd1970], nên không phải lúc nào cũng có một hàm tử quên. Cuốn sách của Mac Lane biến phép liên hợp thành khái niệm trung tâm của ngành, với khẩu hiệu rằng các hàm tử liên hợp xuất hiện ở khắp nơi [@maclane1998].

## Đi tiếp từ đây

Chương 7 chứng minh các định lý hàm tử liên hợp: một hàm tử bảo toàn giới hạn và thỏa mãn một điều kiện về kích thước thì có một liên hợp trái. Chương đó dựng nhóm tự do và compact hóa Stone-Čech của @prop:adj-stone-cech theo cách này, không cần từ và không cần khối lập phương. Chương 8 chỉ ra rằng mỗi phép liên hợp cho một đơn tử $G F$, và các toán tử bao đóng của @sec:adj-galois là các đơn tử trên một tập sắp thứ tự bộ phận. Chương 10 nghiên cứu các phạm trù trong đó $- \times Y$ có một liên hợp phải, như trong @prop:adj-exponential, và phép liên hợp tensor-Hom của các môđun trong một phạm trù monoidal. Chương 11 định nghĩa mở rộng Kan như các liên hợp của phép thu hẹp dọc theo một hàm tử, và Chương 12 dựng bó của một tiền bó như một phản xạ.

Gói `galois` tính liên hợp dưới và liên hợp trên của các ánh xạ đơn điệu giữa các tập sắp thứ tự bộ phận hữu hạn bằng @alg:adj-galois, và toán tử bao đóng của một liên thông Galois. Nó cũng kiểm tra các đẳng thức tam giác của một phép liên hợp giữa các phạm trù hữu hạn. Các kiểm thử của nó kiểm tra hàm phần nguyên, ảnh của các ánh xạ giữa các tập hữu hạn, bao đóng Kuratowski của mọi tôpô trên $3$ điểm và phép liên hợp vị nhóm tự do trên các từ ngắn.

## Mathlib

Trong Mathlib [@mathlib2026], một phép liên hợp `F ⊣ G` là cấu trúc `CategoryTheory.Adjunction`, với các trường `unit` và `counit` và các đẳng thức tam giác `left_triangle_components` và `right_triangle_components` của @def:adj-unit-counit. Song ánh giữa các tập Hom của @def:adj-adjunction là `Adjunction.homEquiv`, và `Adjunction.homEquiv_unit` và `Adjunction.homEquiv_counit` là @eq:adj-transpose. Hai cách dựng của @thm:adj-unit-counit là `Adjunction.mkOfHomEquiv` và `Adjunction.mkOfUnitCounit`. @thm:adj-unique là `Adjunction.leftAdjointUniq`, @prop:adj-compose là `Adjunction.comp`, và @thm:adj-preserves-limits là `Adjunction.rightAdjoint_preservesLimits` cùng với `Adjunction.leftAdjoint_preservesColimits`. Phép liên hợp nhóm tự do là `GrpCat.adj`, abel hóa là `abelianizeAdj`, và @prop:adj-discrete-indiscrete là `TopCat.adj₁` cùng với `TopCat.adj₂`. Một phạm trù con phản xạ là lớp `CategoryTheory.Reflective` trên phép bao hàm, và `compHausToTop.reflective` là @prop:adj-stone-cech, với phản xạ `topToCompHaus`. Một liên thông Galois là `GaloisConnection`, và `GaloisConnection.adjunction` biến nó thành một phép liên hợp giữa các tiền thứ tự. Ánh xạ currying của @prop:adj-exponential là `ContinuousMap.curry`. @thm:adj-adjoint-equivalence là cách dựng `Equivalence.toAdjunction`, cùng với `Equivalence.adjointifyη`, thay đơn vị bằng một đơn vị thỏa mãn các đẳng thức tam giác.

## Sách khác

[@maclane1998, Chapter IV] định nghĩa phép liên hợp qua các tập Hom, qua đơn vị và đối đơn vị và qua các mũi tên phổ dụng, và chứng minh @thm:adj-adjoint-equivalence và @thm:adj-preserves-limits. [@riehl2016, Chapter 4] có nhiều ví dụ và chứng minh tính duy nhất của liên hợp bằng bổ đề Yoneda, như trong @thm:adj-unique. [@leinster2014, Chapter 2] là một nhập môn sơ cấp, với các hàm tử tự do và các liên thông Galois của chương này.
