---
title: "Ghi chú"
source: content/A10-homological-algebra/02-long-exact-sequences/notes.md
source_hash: "c9a8b3e5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ý tưởng về một dãy khớp xuất hiện trong một bản tóm tắt của Hurewicz năm 1941. Kelley và Pitcher đặt tên cho nó vào năm 1947 [@kelley1947]. Với một dãy khớp ngắn các phức xích, họ dựng cấu xạ biên và chứng minh rằng dãy đồng điều dài là khớp. Họ cũng chỉ ra rằng các giới hạn thuận giữ tính khớp và các giới hạn ngược thì không. Eilenberg và Steenrod lấy dãy khớp dài làm một tiên đề của lý thuyết đồng điều, và họ đặt tên cho dãy của Mayer và Vietoris [@eilenbergsteenrod1952]. Ở đây chúng tôi theo lịch sử trong [@weibel1999].

Bockstein nghiên cứu đồng điều với các hệ số khác nhau vào năm 1942 [@bockstein1942], và cấu xạ nối của @sec:lexh-bockstein mang tên ông. Năm 1958, Puppe tìm ra rằng một ánh xạ giữa các không gian và nón của nó cho một dãy kéo dài không dứt, và rằng ánh xạ trở lại sau ba bước dưới dạng một phép treo có dấu [@puppe1958]. @thm:lexh-rotation là dạng của điều này cho các phức.

## Đi tiếp từ đây

Chương 4 dùng @thm:lexh-long-exact và @prop:lexh-natural để dựng dãy khớp dài của một hàm tử dẫn xuất, và tìm ra số hạng mà một giới hạn thêm vào. Chương 5 chẻ @eq:lexh-bockstein ra. Chương 8 lặp lại bước của @exr:lexh-couple không dứt, và điều này cho một dãy phổ. Chương 11 biến @thm:lexh-rotation và bện thành các tiên đề. Trong Chương 12, cấu xạ $\varphi$ của @eq:lexh-phi trở nên khả nghịch, nên ở đó mọi dãy khớp ngắn là một tam giác.

Trong Mathlib [@mathlib2026], dãy khớp dài là `CategoryTheory.ShortComplex.ShortExact.homology_exact₁` cùng hai mệnh đề đi kèm, và cấu xạ nối là `CategoryTheory.ShortComplex.ShortExact.δ`. Nón là `CochainComplex.mappingCone`.

## Sách khác {#sec:lexh-other-books}

Kashiwara và Schapira [@kashiwaraschapira2006, Chapter 11] xét nón trong một phạm trù cộng tính, như chúng ta. Các dấu không giống nhau ở mọi nơi.

- Mathlib có nón của @def:lexh-cone. Nhưng cấu xạ thứ ba của tam giác nón ở đó là $-\pi$. Vậy với nó, phép so sánh với $\delta$ trong @prop:lexh-triangle-sign không có dấu. Theo @exr:lexh-negative, các tam giác của nó xoay theo cùng quy tắc.
- Weibel [@weibel1994, Section 1.5] viết $d(a, b) = (-da,\ db - fa)$, với dấu đối của $f$. Đẳng cấu $(a, b) \mapsto (-a, b)$ dẫn từ nón này đến nón kia. Phép dịch chuyển của ông đi theo chiều ngược lại, nên $A[-1]$ của ông là $A[1]$ của cuốn sách này.

Trước khi chép một khẳng định về các tam giác, hãy so sánh cấu xạ thứ ba trên một ví dụ nhỏ như @ex:lexh-sign.
