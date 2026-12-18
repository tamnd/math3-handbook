---
title: Ghi chú
source: content/F6-category-theory/03-equivalences/notes.md
source_hash: "669990a8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo đầu tiên về phạm trù, của Eilenberg và Mac Lane năm 1945, đã có đẳng cấu phạm trù của @def:eqv-isomorphism [@eilenbergmaclane1945]. Các ví dụ về đẳng cấu tự nhiên trong bài báo, chẳng hạn một không gian và không gian song đối ngẫu của nó, đã chứa các đối ngẫu của @sec:eqv-duality mà chưa dùng đến tên gọi đó. Khái niệm tương đương, với các hàm tử chỉ ngược nhau sai khác một đẳng cấu tự nhiên, được dùng dần trong những năm sau đó, khi các phạm trù của đại số đồng điều và của bó phát triển. Cuốn sách của Mac Lane [@maclane1998] trình bày tiêu chuẩn của @thm:eqv-criterion và các khung ở dạng hiện đại.

Các đối ngẫu có trước phạm trù. Năm 1936, Stone chứng minh rằng mọi đại số Boole là một đại số các tập, và ông nghiên cứu các đại số Boole như các vành, như trong @exr:eqv-stone [@stone1936]. Năm 1937, ông mô tả các không gian của biểu diễn này, đó là các không gian Hausdorff compact có một cơ sở gồm các tập vừa đóng vừa mở [@stone1937]. Đối ngẫu Gelfand cho các đại số hàm và đối ngẫu Pontryagin cho các nhóm abel ra đời trong cùng những năm đó. Trong ngôn ngữ của chương này, mỗi kết quả ấy là một tương đương đối ngẫu. Năm 1958, Morita chỉ ra rằng hai vành có thể có các phạm trù môđun tương đương mà không đẳng cấu với nhau, như trong @exr:eqv-morita.

## Đi tiếp từ đây

Từ đây trở đi, hai phạm trù tương đương được xem là như nhau, và một cách dựng là tốt khi nó được một tương đương giữ lại. Chương 4 chứng minh bổ đề Yoneda, bổ đề cho một hàm tử đầy đủ và trung thành từ mọi phạm trù vào một phạm trù các hàm tử, nên mọi phạm trù tương đương với một phạm trù con đầy của một phạm trù hàm tử. Chương 5 định nghĩa giới hạn, và @prop:eqv-preserves mở rộng được cho giới hạn. Chương 6 định nghĩa các hàm tử liên hợp, và một tương đương là một trường hợp riêng của phép liên hợp. Chương 13 đọc các tên trong Mathlib của chương này.

Gói `equiv` chia các vật của một phạm trù hữu hạn thành các lớp, dựng một khung, và quyết định xem một hàm tử có thỏa hai điều kiện của @thm:eqv-criterion hay không. Với gói này, tiêu chuẩn của @thm:eqv-criterion trở thành một phép tính hữu hạn.

Trong Mathlib [@mathlib2026], một tương đương là cấu trúc `CategoryTheory.Equivalence`, viết là `C ≌ D`. Nó chứa hàm tử, hàm tử ngược, và các đẳng cấu tự nhiên `unitIso : 𝟭 C ≅ functor ⋙ inverse` và `counitIso`, chính là $\eta$ và $\varepsilon$ của @def:eqv-equivalence. Nó cũng chứa một luật tam giác nối hai đẳng cấu này, nên các tương đương của Mathlib là các tương đương liên hợp, một khái niệm đi cùng các phép liên hợp của Chương 6. Mọi tương đương trở thành một tương đương liên hợp sau khi đổi $\varepsilon$, nên không mất gì. Tương đương nghịch đảo là `Equivalence.symm`, và cái hợp thành là `Equivalence.trans`, như trong @prop:eqv-inverse và @prop:eqv-compose. Lớp `Functor.IsEquivalence` nói rằng một hàm tử trung thành, đầy và đạt tới mỗi vật sai khác một đẳng cấu, và `Functor.asEquivalence` dựng cấu trúc từ lớp đó, như trong @thm:eqv-criterion. Điều kiện thứ hai là `Functor.EssSurj`. Một phạm trù khung là `CategoryTheory.Skeletal`, khung là `CategoryTheory.Skeleton` với `skeletonEquivalence : Skeleton C ≌ C`, và khung của một tiền thứ tự là `ThinSkeleton`. Đẳng cấu của @ex:eqv-isomorphisms cho các phạm trù đối là `opOpEquivalence : Cᵒᵖᵒᵖ ≌ C`.

## Sách khác

[@maclane1998, Section IV.4] định nghĩa tương đương, chứng minh tiêu chuẩn, và bàn về các khung. [@riehl2016, Chapter 1] trình bày tương đương với nhiều ví dụ, trong đó có tương đương giữa ma trận và không gian. [@leinster2014, Chapter 1] có một trình bày sơ cấp kèm bài tập. [@andersonfuller1992] là tài liệu chuẩn cho lý thuyết Morita của @exr:eqv-morita.
