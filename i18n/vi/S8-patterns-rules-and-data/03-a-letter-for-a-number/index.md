---
title: "Một chữ cái thay cho một số"
source: content/S8-patterns-rules-and-data/03-a-letter-for-a-number/index.md
source_hash: "ae506049"
translator: agent
reviewed_by: ""
---

Lớp của Kim muốn xếp một hàng dài các hình vuông bằng que kem cho hội chợ của trường. “Mình xếp 100 hình vuông đi,” Kim nói. “Khi đó hàng sẽ dài hết cả bức tường.” Cô giáo hỏi: “Chúng ta phải mua bao nhiêu que?” @fig:ltr-opening cho thấy kế hoạch đó.

::: figure fig:ltr-opening {fig=s8-ltr-opening width=1}
Một hàng 100 hình vuông xếp bằng que kem. Hàng này cần bao nhiêu que?
:::

Ở Chương 2, bạn đã đếm số que của một hàng hình vuông: một que ở bên trái, và 3 que cho mỗi hình vuông. Bạn có thể dùng cách nhìn này cho 10 hình vuông hay cho 50 hình vuông. Trong chương này, bạn viết nó một lần, bằng một chữ cái, để nó đúng với mọi số hình vuông. Khi đó bước thứ 100 chỉ là một phép tính ngắn.

## Mục tiêu

Trong chương này, bạn học cách:

- viết một quy tắc bằng lời, rồi bằng một chữ cái thay cho số thứ tự của bước;
- đặt một số vào chỗ của chữ cái, và tính quy tắc theo đúng thứ tự;
- viết $3 \times n$ ở dạng ngắn $3n$;
- hiểu một chữ cái là một số, chứ không phải một đồ vật;
- tìm quy tắc của một mẫu từ hình vẽ hoặc từ dãy số của nó.

## Trước khi bắt đầu

Bạn nhìn ra được phần giữ nguyên và các phần lớn thêm trong một mẫu (@sec:grw-what-changes, @sec:grw-matchsticks). Bạn tìm được bước nhảy của một dãy (@sec:nxt-find-jump). Bạn biết rằng phải nhân trước rồi mới cộng, như trong $1 + 3 \times 4 = 13$ (S4, Chương 7).

::: note {for=parents}
Chương này là bước đầu tiên vào đại số. Chữ cái $n$ luôn là một số: số thứ tự của bước, có thể là 1, 2, 3 hay 100. Quy tắc $3n + 1$ là cách nói ngắn của “ba lần số thứ tự của bước, rồi thêm một”. Có hai lỗi hay gặp cần chú ý. Lỗi thứ nhất là đọc $3n$ như một số có hai chữ số, nên $3n$ với $n = 5$ thành 35. Lỗi thứ hai là hiểu chữ cái như tên viết tắt của một đồ vật, kiểu “$a$ là táo”. Cách giúp trẻ: hãy đề nghị trẻ nói mỗi quy tắc bằng lời, và kiểm tra một quy tắc bằng cách thay 1, 2 và 3 vào chữ cái rồi so với hình vẽ.
:::
