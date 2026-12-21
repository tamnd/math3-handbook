---
title: Ghi chú
source: content/F6-category-theory/11-kan-extensions/notes.md
source_hash: "2b2e712d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Kan dựng các mở rộng mang tên ông trong bài báo năm 1958 của ông về các hàm tử liên hợp, bằng các giới hạn trên những phạm trù mà nay được gọi là phạm trù dấu phẩy, như trong @sec:kan-pointwise [@kan1958]. Các biểu diễn cảm sinh của Frobenius là những ví dụ có trước, và @sec:kan-induced đưa ra dạng tương tự của chúng cho các $G$-tập.

Gabriel và Ulmer nghiên cứu các mở rộng Kan và các hàm tử trù mật trong cuốn sách của họ về các phạm trù trình bày được địa phương [@gabrielulmer1971]. Định lý trù mật của @sec:kan-density là một trong các công cụ của họ. Mac Lane kết thúc chương về các mở rộng Kan trong cuốn sách của ông bằng mục “Mọi khái niệm đều là mở rộng Kan”, với danh sách của @sec:kan-adjoints [@maclane1998, Section X.7].

## Đi tiếp từ đây

Chương 12 nghiên cứu các tiền bó và các bó trên một không gian tôpô. Phép mở rộng dọc theo phép nhúng Yoneda cho hiện thực hình học của một tập đơn hình. Với hàm tử gửi $[n]$ tới xích $[n]$ xem như một phạm trù, liên hợp phải của phép mở rộng là thần kinh của một phạm trù, và tập G5 phát triển các phương pháp đơn hình này. Tập A6 trình bày tích tensor của các môđun, vốn là một đối mút.

Gói `kan` cài đặt các thuật toán của @sec:kan-compute, và các phép thử của nó kiểm tra các kết quả của chương này trên các phạm trù nhỏ và các nhóm nhỏ.

## Mathlib

Trong Mathlib [@mathlib2026], một mở rộng Kan trái của `F` dọc theo `L` là một `Functor.LeftExtension`, và `Functor.IsLeftKanExtension` nói rằng nó là phổ dụng. Mở rộng được chọn là `Functor.leftKanExtension` với đơn vị `Functor.leftKanExtensionUnit`, và các khái niệm đối ngẫu là `Functor.RightExtension`, `Functor.IsRightKanExtension` và `Functor.rightKanExtension`. Các hàm tử `Functor.lan` và `Functor.ran` cho @thm:kan-adjoint qua `Functor.lanAdjunction` và `Functor.ranAdjunction`.

Các phạm trù dấu phẩy trên một vật là `CostructuredArrow` và `StructuredArrow`. Các mở rộng theo điểm của @def:kan-pointwise là `Functor.LeftExtension.IsPointwiseLeftKanExtension` và `Functor.HasPointwiseLeftKanExtension`. Công thức @eq:kan-pointwise là `Functor.leftKanExtensionObjIsoColimit`, và @prop:kan-preserve dùng `Functor.PreservesLeftKanExtension`.

Định lý trù mật là `Functor.Elements.isColimitYonedaCocone`, và `denseAtYoneda` phát biểu nó bằng các phạm trù dấu phẩy. Phép liên hợp của @thm:kan-yoneda-extension là `Presheaf.restrictedULiftYonedaAdjunction`. Mút và đối mút là `Limits.end_` và `Limits.coend`, với `Limits.Wedge` và `Limits.Cowedge`. Thần kinh là `nerve`, và `nerveAdjunction` làm cho `nerveFunctor` thành một liên hợp phải.

## Sách khác

[@maclane1998, Chapter X] trình bày các mở rộng Kan, các đối mút, công thức theo điểm và tính trù mật. [@riehl2016, Chapter 6] chứng minh công thức theo điểm và liệt kê các khái niệm là mở rộng Kan, với nhiều ví dụ từ tôpô.
