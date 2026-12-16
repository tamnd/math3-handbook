---
title: "Tham gia một dự án"
source: content/F4-formal-mathematics/10-large-projects/06-blue-contribute.md
source_hash: "1270f7f8"
translator: agent
reviewed_by: ""
---

Các dự án của chương này nhận công sức từ những người mới với Lean. Một bản thiết kế làm điều này thành có thể: nó cắt công việc thành các nút mà một người mới có thể nhận từng nút một. Mục này cho thấy đường đi của một nút, từ lúc được chọn tới lúc được hợp nhất. @fig:blue-contribute cho thấy đường đi đó.

## Từ một nút tới một lần hợp nhất

Trước hết hãy đọc bản thiết kế, chưa đọc mã Lean. Tìm một nút đã sẵn sàng mà chưa ai làm. Đọc phát biểu của nó, các nút mà nó dùng và chứng minh của nó trên giấy. Nếu bạn không hiểu chứng minh trên giấy, bạn sẽ không hiểu nó trong Lean, nên hãy chọn một nút khác hoặc hỏi.

Sau đó hãy nhận nút. Mỗi dự án nói nhận ở đâu: trên kênh Zulip của nó, trong một issue của kho mã, hoặc trong một danh sách công việc. Một lời nhận nút báo cho những người khác rằng bạn đang làm nút đó, để hai người không làm cùng một việc. Nhiều dự án gỡ một lời nhận sau vài tuần không có tin tức.

::: figure fig:blue-contribute {fig=f4-blue-contribute width=1.0}
Đường đi của một nút từ lúc được nhận tới lúc được hợp nhất. Các bước màu xanh lam là của bạn. Các bước màu xám do người khác làm: những người bảo trì dự án và các bước kiểm tra tự động của nó. Một mũi tên quay lại từ bước duyệt nghĩa là bạn sửa mã và đẩy lên lần nữa.
:::

Bây giờ hãy làm việc trên một nhánh của bản sao kho mã của riêng bạn:

1. Tạo một bản fork của kho mã, clone bản fork của bạn, và tạo một nhánh cho nút.
2. Lấy Mathlib đã biên dịch bằng `lake exe cache get`, như ở Chương 1, để bạn không phải tự biên dịch Mathlib.
3. Tìm phát biểu của nút. Trong phần lớn các dự án nó đã có trong Lean, với `sorry` là chứng minh. Nếu chưa có, hãy viết phát biểu trước.
4. Thay `sorry` bằng một chứng minh. Hãy dùng các tên mà bản thiết kế đưa ra cho các nút mà bạn dùng.
5. Chạy `lake build`. Nó không được báo lỗi nào và không được cảnh báo rằng một khai báo trong nút của bạn dùng `sorry`. Hãy kiểm tra nút của bạn bằng `#print axioms`, như trong @def:ide-sorry: `sorryAx` không được có trong danh sách.
6. Đẩy nhánh lên và mở một pull request. Hãy nói nó chứng minh nút nào.

Sau đó dự án chạy các bước kiểm tra của nó trên pull request của bạn, và một người bảo trì đọc nó. Việc duyệt thường yêu cầu sửa đổi: một tên tốt hơn, một chứng minh ngắn hơn, hoặc một bổ đề nên được đưa vào Mathlib. Hãy sửa rồi đẩy lên lần nữa. Khi pull request được hợp nhất, bản thiết kế nhận dấu `\leanok` trong chứng minh của nút của bạn. Một số dự án thêm dấu này bằng tay, và một số làm việc đó tự động.

## Làm việc cùng người khác

Một dự án của nhiều người chỉ chạy được khi mỗi người làm cho công việc của những người khác dễ hơn. Vài quy tắc sẽ giúp ích.

- Mỗi lần chỉ nhận một nút. Hãy nhận nút tiếp theo khi nút đầu tiên đã được hợp nhất.
- Nếu bạn dừng, hãy nói ra, và gỡ lời nhận của bạn. Hãy đẩy lên phần việc bạn đã làm, vì một phần của một chứng minh có thể giúp người tiếp theo.
- Đừng sửa một phát biểu mà người khác đang dùng khi chưa hỏi trước. Một phát biểu bị sửa có thể làm hỏng chứng minh của mọi nút dùng nó.
- Giữ mỗi pull request nhỏ. Một nút, hoặc vài bổ đề nhỏ cho một nút, thì dễ duyệt. Một pull request lớn phải chờ lâu.
- Theo cách đặt tên và văn phong của Mathlib. Phần lớn các dự án muốn rốt cuộc các bổ đề của họ được đưa vào Mathlib.
- Nếu một bước của chứng minh trên giấy sai hoặc quá lớn, hãy nói điều đó trên kênh Zulip. Bản thiết kế sẽ thay đổi. Trong dự án PFR, công việc trong Lean đã tìm ra một lỗi dấu trong bài báo theo cách này.

Bản thân Mathlib cũng làm việc như vậy, nhưng không có bản thiết kế. Những người bảo trì của nó duyệt từng pull request, và các quy tắc về tên và văn phong của nó được viết ra. Đóng góp đầu tiên cho một dự án là một cách tốt để học các quy tắc này trước khi bạn đóng góp cho Mathlib.

::: check chk:blue-contribute
1. Vì sao bạn nên đọc bản thiết kế trước mã Lean?
2. Nút của bạn biên dịch không có lỗi, nhưng `lake build` cảnh báo rằng nó dùng `sorry`. Bạn kiểm tra gì tiếp theo?
3. Vì sao mở hai pull request nhỏ thì tốt hơn mở một pull request lớn?
:::
