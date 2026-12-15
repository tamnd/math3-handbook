---
title: "Parabol: đồ thị của $y = ax^2 + bx + c$"
source: content/S15-polynomials-and-quadratic-equations/09-parabolas/index.md
source_hash: "3f47d6ff"
translator: agent
reviewed_by: ""
---

Một vòi phun nước phun một tia nước thẳng lên từ một đầu vòi cao 0.5 m so với mặt bể. Một máy quay đo độ cao của một giọt nước sau mỗi 0.1 s:

| thời gian $t$ (s) | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 |
|---|---|---|---|---|---|---|---|---|---|
| độ cao $h$ (m) | 0.5 | 0.85 | 1.1 | 1.25 | 1.3 | 1.25 | 1.1 | 0.85 | 0.5 |

Các độ cao tăng lên, dừng ở 1.3 m, rồi lại giảm xuống theo đúng các bước như vậy (@fig:par-opening). Bảng đối xứng qua $t = 0.4$. Khi nào giọt nước chạm mặt bể, ở độ cao 0? Bảng dừng quá sớm nên không cho biết điều đó.

::: figure fig:par-opening {fig=s15-par-opening width=0.8}
Các độ cao của giọt nước tại các thời điểm $0, 0.1, \dots, 0.8$ s, và đường cong $h = 0.5 + 4t - 5t^2$ đi qua chúng. Điểm cao nhất là $(0.4, 1.3)$. Đường cong tiếp tục đi xuống dưới điểm cuối cùng và đạt độ cao 0 gần $t = 0.91$ s.
:::

Các điểm nằm trên đường cong $h = 0.5 + 4t - 5t^2$. Một đường cong như vậy là một parabol, đồ thị của một đa thức bậc hai. Trong chương này, ta học cách đọc một parabol từ phương trình của nó: nó quay về hướng nào, điểm cao nhất hoặc thấp nhất của nó ở đâu, và nó gặp các trục tọa độ ở đâu. Ở cuối chương, ta tìm phương trình của vòi phun nước từ ba điểm của nó, và trả lời câu hỏi trên.

::: note {for=teachers}
Mục 1 vẽ $y = x^2$ từ một bảng giá trị, chứng minh tính đối xứng và sự tăng của nó, và đặt tên cho parabol, đỉnh và trục của nó. Mục 2 dịch chuyển đồ thị của $y = ax^2$ sang phải $h$ đơn vị và lên trên $k$ đơn vị, với một chứng minh theo dõi từng điểm. Mục 3 nối điều này với dạng hoàn thành bình phương của Chương 7: mọi đồ thị $y = ax^2 + bx + c$ là một bản sao đã dịch chuyển của $y = ax^2$, với đỉnh $\left(-\frac{b}{2a}, -\frac{D}{4a}\right)$. Mục 4 đưa ra một phương pháp vẽ phác, và Mục 5 tìm một parabol đi qua ba điểm. Hãy để học sinh tự vẽ $y = x^2$ bằng tay trên giấy kẻ ô một lần, với nhiều điểm gần đỉnh. Các lỗi điển hình là đỉnh ở $\frac{b}{2a}$ thay vì $-\frac{b}{2a}$, dịch sang trái cho $(x - 3)^2$, và một chữ V nhọn thay vì một đỉnh tròn.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. vẽ đồ thị của $y = ax^2$, và cho biết $a$ làm thay đổi nó như thế nào;
2. đọc ra đỉnh, trục đối xứng và hướng của parabol từ dạng đỉnh $y = a(x - h)^2 + k$;
3. tìm đỉnh và các giao điểm với các trục của $y = ax^2 + bx + c$, và dựa vào $a$ và $D$ để biết nó là hình nào trong sáu hình;
4. vẽ phác một parabol từ một vài điểm đã tính và tính đối xứng của nó;
5. tìm phương trình của một parabol từ đỉnh và một điểm của nó, hoặc từ ba điểm.

## Kiến thức cần có

Bạn cần đồ thị của các đường thẳng và các điểm trong mặt phẳng tọa độ từ các năm học trước. Từ Chương 7, bạn cần dạng hoàn thành bình phương $a(x - h)^2 + k$ (@prop:cs-general-form). Từ Chương 8, bạn cần biệt thức $D = b^2 - 4ac$ và số nghiệm (@thm:qf-discriminant).
