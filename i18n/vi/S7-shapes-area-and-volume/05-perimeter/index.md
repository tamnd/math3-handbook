---
title: "Chu vi: đường đi quanh hình"
source: content/S7-shapes-area-and-volume/05-perimeter/index.md
source_hash: "1fdb0dbd"
translator: agent
reviewed_by: ""
---

Trường có một luống vườn mới. Đó là một [[rectangle|hình chữ nhật]] dài 6 m và rộng 4 m. Lan, Ben và Kim phải mua hàng rào để rào quanh luống, để đàn vịt ở ao của trường không vào được. Hãy nhìn @fig:perim-opening.

::: figure fig:perim-opening {fig=s7-perim-opening width=0.9}
Luống vườn dài 6 m và rộng 4 m, với một cây cọc ở mỗi mét hàng rào. Các mũi tên đi hết một vòng quanh luống, từ điểm xuất phát. Ben cộng 6 với 4. Kim đi một vòng quanh luống và đếm được 20 m.
:::

Ben nói: “Luống vườn có 6 m và 4 m. Vậy ta cần $6 + 4 = 10$ m hàng rào.”

Kim không trả lời. Bạn ấy đứng ở một góc và đi dọc theo mép luống. Bạn ấy đếm các bước chân dài 1 m: 6 bước dọc cạnh trước, 4 bước lên cạnh bên, 6 bước dọc cạnh sau và 4 bước xuống cạnh bên kia. Bạn ấy nói: “Mình đã đi 20 m, và mình đã quay về chỗ xuất phát.”

Kim nói đúng. Hàng rào đi hết một vòng quanh luống, dọc theo cả bốn cạnh, còn Ben chỉ đếm hai cạnh. Độ dài của đường đi hết một vòng quanh một hình có một tên riêng: chu vi. Trong chương này, bạn tìm chu vi của nhiều hình, từ hình tam giác tới những khu vườn có bậc. Bạn cũng thấy rằng hai hình có cùng chu vi có thể chiếm những phần mặt đất rộng hẹp khác nhau.

## Mục tiêu

Trong chương này, bạn học cách:

- nói chu vi của một hình là gì, và tìm chu vi bằng cách cộng độ dài các cạnh;
- đo chu vi của một hình cong bằng một sợi dây;
- tìm chu vi của hình chữ nhật bằng $2 \times (\text{chiều dài} + \text{chiều rộng})$, và của hình vuông bằng $4 \times \text{cạnh}$, và nói vì sao các quy tắc này đúng;
- tìm các cạnh còn thiếu của một hình có bậc, và dùng mẹo bậc thang;
- giải các bài toán về hàng rào, cọc và khung, với mọi độ dài cùng một đơn vị;
- tìm một cạnh còn thiếu khi biết chu vi, và thấy rằng cùng một chu vi có thể bao quanh những hình có kích thước khác nhau.

## Trước khi bắt đầu

Bạn đã biết đo một độ dài bằng thước theo xăng-ti-mét và theo mét (S2, Chương 9). Bạn đã biết đổi một độ dài từ đơn vị này sang đơn vị khác, như 1.5 m thành 150 cm (S6, Chương 8). Bạn đã biết cộng và nhân các số thập phân (S6, Chương 4 và 5). Bạn đã biết hình chữ nhật, hình vuông và hình tam giác (S1, Chương 10), và bạn đã biết đa giác và đa giác đều (Chương 3). Ở S3, Chương 9, bạn đã tìm diện tích của một hình bằng cách đếm ô vuông. Hãy chuẩn bị sẵn một cái thước, một sợi dây và vài tờ giấy kẻ ô vuông.

::: note {for=parents}
Chu vi là đại lượng đầu tiên trong ba đại lượng của cuốn sách này, và là đại lượng dễ nhất: nó là một độ dài, và trẻ đã đo độ dài từ S2. Phần khó đến sau, khi diện tích xuất hiện ở Chương 6 và hai đại lượng bắt đầu lẫn vào nhau. Vì thế chương này mỗi lần đều nói rõ chu vi đếm cái gì: độ dài của đường viền, theo xăng-ti-mét hoặc theo mét, và không bao giờ là các ô vuông bên trong. Có hai lỗi thường gặp. Một lỗi là chỉ cộng hai cạnh của hình chữ nhật, như Ben làm trong câu chuyện mở đầu. Lỗi kia là đếm các ô vuông dọc theo đường viền của một hình trên giấy kẻ ô vuông, thay vì đếm các cạnh ô.
:::
