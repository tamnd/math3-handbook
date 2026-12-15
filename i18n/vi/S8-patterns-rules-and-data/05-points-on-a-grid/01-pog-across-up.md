---
title: Sang ngang, rồi lên trên
source: content/S8-patterns-rules-and-data/05-points-on-a-grid/01-pog-across-up.md
source_hash: "626356cc"
translator: agent
reviewed_by: ""
---

Bản đồ của Kim có hai tia số. Một tia chạy ngang dọc theo đáy lưới, và tia kia đi lên dọc theo cạnh trái của lưới. Chúng gặp nhau ở góc, nơi cả hai tia đều ghi số 0. Góc này là **gốc tọa độ** của lưới. Trên bản đồ của Kim, cái cổng nằm ở gốc tọa độ.

Để gọi tên một điểm nơi hai đường kẻ của lưới cắt nhau, hãy bắt đầu ở gốc tọa độ. Đếm xem bạn đi sang ngang bao xa, rồi đi lên bao xa. @fig:pog-across cho thấy một điểm sang ngang 3 và lên 2. Ta viết điểm đó là $(3, 2)$: hai số trong ngoặc, có dấu phẩy ở giữa.

::: figure fig:pog-across {fig=s8-pog-across width=0.8}
Điểm $(3, 2)$. Từ gốc tọa độ, đi sang ngang 3, rồi đi lên 2.
:::

Hai số của một điểm là các **tọa độ** của nó. Tọa độ thứ nhất cho biết phải đi sang ngang bao xa. Tọa độ thứ hai cho biết phải đi lên bao xa. Kho báu trên bản đồ của Kim nằm ở điểm $(4, 3)$.

Để nhớ thứ tự, hãy nghĩ tới một tòa nhà: “đi dọc hành lang, rồi lên cầu thang”.

::: example ex:pog-plot (Đánh dấu một điểm)
Để đánh dấu điểm $(5, 1)$, hãy đặt ngón tay lên gốc tọa độ. Di chuyển nó sang ngang 5, dọc theo tia số ở dưới. Rồi di chuyển nó lên 1. Vẽ một chấm ở đó, và viết $(5, 1)$ cạnh chấm đó.
:::

::: example ex:pog-read (Đọc một điểm)
Để đọc tọa độ của một điểm, hãy đi thẳng xuống từ điểm đó tới tia số ở dưới, và đọc số ở đó: đó là tọa độ thứ nhất. Rồi đi thẳng sang ngang từ điểm đó tới tia số bên trái, và đọc số ở đó: đó là tọa độ thứ hai.
:::

::: pitfall pit:pog-count-from-one (Đếm từ 0)
Ben đếm các đường kẻ từ gốc tọa độ là “1, 2, 3” và đánh dấu $(3, 2)$ gần hơn đúng một ô. Gốc tọa độ là 0, không phải 1. Hãy đếm số ô mà bạn đi qua, hoặc đọc các số trên tia số.
:::

::: check chk:pog-across-up
1. Trên bản đồ ở @fig:pog-opening, cái ao ở đâu? Cái ghế dài ở đâu?
2. Đánh dấu các điểm $(2, 5)$ và $(6, 3)$ trên giấy kẻ ô vuông.
3. Một điểm ở sang ngang 7 và lên 0. Hãy viết tọa độ của nó.
:::
