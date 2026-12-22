---
title: Ghi chú
source: content/F6-category-theory/02-functors/notes.md
source_hash: "ed46fb22"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1945 của Eilenberg và Mac Lane có tên “General theory of natural equivalences” (Lý thuyết tổng quát về các tương đương tự nhiên) [@eilenbergmaclane1945]. Đối tượng của bài báo là phép biến đổi tự nhiên, còn phạm trù và hàm tử xuất hiện như những công cụ cần có để phát biểu khái niệm đó. Các ví dụ đầu tiên của họ chính là các ví dụ của @thm:fnt-double-dual và @exr:fnt-character-dual: một không gian hữu hạn chiều và không gian song đối ngẫu của nó, một nhóm abel hữu hạn và nhóm các đặc trưng của các đặc trưng của nó. Chúng đẳng cấu với nhau theo một cách không cần lựa chọn gì, trong khi một không gian và không gian đối ngẫu của nó chỉ đẳng cấu sau khi chọn một cơ sở. Họ cũng đã có phạm trù các hàm tử từ một phạm trù đến một phạm trù khác, với các phép biến đổi tự nhiên làm cấu xạ.

Năm 1945, hàm tử phản biến được định nghĩa riêng, tách khỏi hàm tử hiệp biến. Bài báo đã đưa vào phạm trù đối, và đã nhận xét rằng một hàm tử phản biến là một hàm tử hiệp biến trên phạm trù đối, như trong @def:fnt-contravariant. Các hàm tử Hom và các hàm tử hai biến của @thm:fnt-bifunctor cũng đã có trong bài báo đầu tiên đó. Tích tensor và nhóm các đồng cấu của tôpô đại số là những ví dụ mà Eilenberg và Mac Lane cần đến. Các quy tắc hợp thành phép biến đổi tự nhiên với hàm tử, và luật hoán đổi của @thm:fnt-interchange, trở thành công cụ chuẩn trong những năm sau đó. Cuốn sách của Mac Lane [@maclane1998] là tài liệu kinh điển trình bày toàn bộ nội dung này.

## Đi tiếp từ đây

Chương 3 hỏi khi nào một hàm tử làm cho hai phạm trù như nhau sai khác một đẳng cấu tự nhiên. Hàm tử $\mathrm{Mat}_K \to \mathsf{Vect}_K$ của @prop:fnt-mat-vect là ví dụ đầu tiên: nó đầy đủ và trung thành, nó không phải là một đẳng cấu phạm trù, và Chương 3 chứng minh rằng nó là một tương đương. Chương 4 nghiên cứu các hàm tử Hom của @def:fnt-hom-functors và chứng minh bổ đề Yoneda, bổ đề mô tả các phép biến đổi tự nhiên đi ra từ một hàm tử Hom. Phạm trù hàm tử $[\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ gồm các tiền bó là khung cảnh của chương đó. Chương 5 định nghĩa giới hạn là một nón tự nhiên trên một hàm tử từ một phạm trù nhỏ, tức là một biểu đồ như trong @ex:fnt-diagrams. Chương 6 định nghĩa các hàm tử liên hợp, chẳng hạn các hàm tử tự do và các hàm tử quên của @sec:fnt-functors. Chương 13 trở lại với 2-phạm trù gồm các phạm trù, các hàm tử và các phép biến đổi tự nhiên.

Gói `functors` kiểm tra các luật của một hàm tử giữa các phạm trù hữu hạn, đếm các phép biến đổi tự nhiên, và quyết định xem một hàm tử có đầy hay trung thành hay không. Các chương sau dùng gói này cho các hàm tử biểu diễn được, các giới hạn và các phép liên hợp của các phạm trù hữu hạn.

Trong Mathlib [@mathlib2026], một hàm tử là `CategoryTheory.Functor`, viết là `C ⥤ D`, với `F.obj` và `F.map` và các luật `Functor.map_id` và `Functor.map_comp`. Một phép biến đổi tự nhiên là `CategoryTheory.NatTrans`, một cấu xạ `F ⟶ G` của phạm trù hàm tử `CategoryTheory.Functor.category`, với luật `NatTrans.naturality`. Một đẳng cấu tự nhiên là một đẳng cấu `F ≅ G` của phạm trù hàm tử, và `NatIso.ofComponents` dựng nó từ các thành phần như trong @thm:fnt-componentwise-iso. Cái hợp thành ngang là `NatTrans.hcomp`, và luật hoán đổi là `NatTrans.exchange`. Hàm tử trung thành và hàm tử đầy là các lớp kiểu `Functor.Faithful` và `Functor.Full`, còn `Functor.FullyFaithful` là cấu trúc cho các ánh xạ ngược trên các tập hom. Một phạm trù cụ thể là `CategoryTheory.ConcreteCategory`, hàm tử quên là `CategoryTheory.forget`, song hàm tử hom của @ex:fnt-hom-bifunctor là `Functor.hom`, và phạm trù các phạm trù nhỏ là `CategoryTheory.Cat`. Phạm trù $\mathsf{B}M$ của một vị nhóm là `CategoryTheory.SingleObj`, phạm trù các tác động của một nhóm là `Action`. Ánh xạ tự nhiên từ một không gian đến không gian song đối ngẫu của nó là `Module.Dual.eval`, và trong trường hợp hữu hạn chiều nó là đẳng cấu `Module.evalEquiv`.

## Sách khác

[@maclane1998, Chapters I and II] định nghĩa hàm tử và phép biến đổi tự nhiên, phạm trù các phạm trù và các phạm trù hàm tử, và có nhiều ví dụ từ đại số và tôpô. [@riehl2016, Chapter 1] có cùng nội dung với nhiều ví dụ hơn, và trình bày chi tiết không gian song đối ngẫu cùng các ví dụ khác về tính tự nhiên. [@leinster2014, Chapter 1] là cuốn nhẹ nhàng nhất trong ba cuốn, với nhiều bài tập ngắn về hàm tử và tính tự nhiên.
