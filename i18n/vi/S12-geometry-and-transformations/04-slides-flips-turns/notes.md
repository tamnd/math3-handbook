---
title: Ghi chú
source: content/S12-geometry-and-transformations/04-slides-flips-turns/notes.md
source_hash: "48a91688"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn Cơ sở của Euclid, viết vào khoảng năm 300 trước Công nguyên, đã dùng một phép biến đổi. Mệnh đề 4 của Quyển I nói rằng hai tam giác có hai cạnh bằng nhau và góc xen giữa bằng nhau thì có đáy bằng nhau. Euclid chứng minh nó bằng cách đặt tam giác này lên tam giác kia: tam giác thứ nhất được áp lên tam giác thứ hai, và các đỉnh của nó rơi vào các đỉnh của tam giác thứ hai [@joyce1996c]. Khái niệm chung 4 của ông nói rằng những thứ trùng khít với nhau thì bằng nhau [@joyce1996c]. Như vậy, một bản can khớp lên một hình đã là một công cụ của hình học ngay từ đầu.

Euclid ít khi dùng phương pháp này, và những người đọc về sau đã hỏi liệu một chứng minh có được phép dời một hình hay không. Năm 1872, Felix Klein đưa ra câu trả lời mà chương này đi theo. Trong chương trình Erlangen của mình, ông nói rằng mỗi môn hình học nghiên cứu những tính chất mà một họ các phép biến đổi giữ lại [@kleiner1986]. Với hình học của cuốn sách này, các phép biến đổi là các phép dời hình, và những tính chất chúng giữ lại là độ dài, góc, đường thẳng và các đường thẳng song song. Họ các phép biến đổi này đã trở thành một trong những ví dụ đầu tiên về một nhóm [@kleiner1986].

::: note {for=history}
Bạn có biết? Euclid dời một tam giác trong Mệnh đề 4 của Quyển I, nhưng trong hầu hết các chứng minh khác, ông tránh dùng phép biến đổi. Mệnh đề 2 của Quyển I sao chép một đoạn thẳng tới một điểm cho trước bằng một phép dựng các đường tròn [@joyce1996c]. Ngày nay, ta sẽ trượt đoạn thẳng tới đó bằng một bản can.
:::

## Những gì tiếp theo

Chương 5 gọi hai hình là bằng nhau khi một phép dời hình biến hình này thành hình kia. Khi đó các cạnh bằng nhau và các góc bằng nhau của các tam giác bằng nhau suy ra từ @prop:mov-basic. Chương 6 thêm một phép biến đổi không phải là phép dời hình, phép vị tự từ một điểm, giữ nguyên góc và thay đổi mọi độ dài theo cùng một tỉ số. Trong S14, phép quay một phần tư vòng $(x, y) \mapsto (-y, x)$ của @prop:mov-quarter-turn cho phép kiểm tra hai đường thẳng vuông góc. S16 không dùng các phép dời hình: nó lấy trường hợp bằng nhau cạnh-góc-cạnh (SAS) của tam giác làm tiên đề, thay cho sự kiện cơ bản của chương này. Trong S23, một phép trượt trở thành phép cộng một vectơ, và các phép biến đổi của mặt phẳng trở thành những ví dụ đầu tiên về nhóm.

## Sách khác

Coxeter và Greitzer [@coxeter1967] có một chương về các phép biến hình. Chương này xét các phép trượt, phép quay, phép quay nửa vòng, phép lật và phép vị tự, và dùng chúng để giải các bài toán về tam giác. Jacobs [@jacobs2003] có một chương về các phép biến hình. Chương đó tạo ra phép trượt và phép quay từ hai phép lật, như @thm:mov-two-flips làm. Kiselev [@kiselev2006] chứng minh các sự kiện về tam giác bằng nhau bằng phương pháp của Euclid, đặt tam giác này lên tam giác kia. Armstrong [@armstrong1988] bắt đầu từ các phép đối xứng của các hình và biến chúng thành các nhóm. Đó là một cuốn sách để học về sau.
