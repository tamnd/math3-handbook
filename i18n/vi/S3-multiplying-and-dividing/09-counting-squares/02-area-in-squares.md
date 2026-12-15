---
title: Diện tích tính bằng ô vuông
source: content/S3-multiplying-and-dividing/09-counting-squares/02-area-in-squares.md
source_hash: "18805476"
translator: agent
reviewed_by: ""
---

Phần mặt phẳng mà một hình phủ lên là **diện tích** của nó. Ta đo diện tích bằng các ô vuông. Diện tích của một hình là số ô vuông phủ kín nó, không có khe hở và không chồng lên nhau. Trong @fig:csq-cover, diện tích của hình (a) là 9 ô vuông, và diện tích của hình (b) là 10 ô vuông.

Các hình có cùng diện tích có thể trông khác nhau. Mỗi hình trong @fig:csq-same được làm từ 6 ô vuông, nên mỗi hình có diện tích 6 ô vuông.

::: figure fig:csq-same {fig=s3-csq-same width=1}
Bốn hình có diện tích 6 ô vuông: (a) một hàng 6 ô; (b) 2 hàng, mỗi hàng 3 ô; (c) một hình chữ L; (d) một hình bậc thang.
:::

::: proposition prop:csq-same (Di chuyển các ô vuông, giữ nguyên diện tích)
Nếu bạn di chuyển các ô vuông của một hình để tạo một hình mới, và bạn không thêm hay bớt ô vuông nào, thì hình mới có cùng diện tích.
:::

::: proof (Vì sao lại như vậy)
Diện tích là số ô vuông. Khi bạn di chuyển các ô vuông, bạn không thay đổi số lượng của chúng. Vậy số đếm, và diện tích, vẫn giữ nguyên.
:::

::: example ex:csq-cut (Cắt và di chuyển)
Một dải gồm 2 hàng, mỗi hàng 6 ô vuông, có diện tích 12 ô vuông. Cắt nó thành hai mảnh, mỗi mảnh 2 hàng, mỗi hàng 3 ô, rồi đặt một mảnh lên trên mảnh kia. Hình mới có 4 hàng, mỗi hàng 3 ô vuông, và diện tích của nó cũng là 12 ô vuông.
:::

::: pitfall pit:csq-count-twice (Mỗi ô vuông chỉ đếm một lần)
Lan đếm các ô vuông của một hình theo từng hàng, rồi lại đếm dọc theo cột đầu tiên. Bạn ấy đếm ô vuông ở góc hai lần, và được thừa một ô. Hãy chấm một chấm vào mỗi ô vuông khi bạn đếm nó. Khi đó bạn thấy được những ô vuông nào bạn đã đếm.
:::

::: check chk:csq-same
1. Vẽ ba hình khác nhau có diện tích 4 ô vuông.
2. Một hình có 3 hàng, mỗi hàng 2 ô vuông. Lan chuyển một ô vuông ra cuối một hàng. Diện tích của hình mới là bao nhiêu?
3. Một hình dài và hẹp và một hình vuông có thể có cùng diện tích không? Hãy cho một ví dụ.
:::
