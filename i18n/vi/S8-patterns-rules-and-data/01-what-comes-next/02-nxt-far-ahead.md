---
title: Đi thật xa dọc theo một mẫu
source: content/S8-patterns-rules-and-data/01-what-comes-next/02-nxt-far-ahead.md
source_hash: "25eff9c1"
translator: agent
reviewed_by: ""
---

Kim muốn biết màu của hạt thứ 40. Bạn ấy không muốn xâu 40 hạt trước. Ben đánh số các hạt, như trong @fig:nxt-groups. Các hạt trắng là các hạt 3, 6, 9, 12, và cứ thế. Chúng là các số của bảng nhân 3, vì mỗi phần lặp kết thúc bằng một hạt trắng.

::: figure fig:nxt-groups {fig=s8-nxt-groups width=1}
20 hạt đầu tiên, được đánh số và cắt thành các phần lặp gồm 3 hạt. Hạt 20 là hạt thứ hai của một phần lặp, nên nó màu tím.
:::

Vậy hạt 39 màu trắng, vì $13 \times 3 = 39$. Hạt 40 đứng sau nó, là hạt đầu tiên của một phần lặp mới. Nó màu tím.

Bạn có thể nói điều này bằng một phép chia. $40 \div 3 = 13$ dư 1. Có 13 phần lặp đầy đủ, và thêm 1 hạt. Hạt đó là hạt đầu tiên của một phần lặp, nên nó màu tím.

::: proposition prop:nxt-far (Vị trí trong phần lặp)
Một mẫu lặp lại có phần lặp gồm $k$ vật. Để tìm vật thứ $m$, hãy chia $m$ cho $k$. Nếu số dư là $r$, vật thứ $m$ giống vật thứ $r$ của phần lặp. Nếu số dư là 0, vật thứ $m$ là vật cuối cùng của phần lặp.
:::

::: proof (Vì sao lại như vậy)
Hãy cắt mẫu thành các phần lặp, như trong @fig:nxt-groups. Mỗi phần lặp có $k$ vật. Phép chia cho biết có bao nhiêu phần lặp đầy đủ đứng trước vật thứ $m$, và số dư cho biết vật thứ $m$ nằm sâu bao nhiêu trong phần lặp tiếp theo. Khi số dư là 0, vật thứ $m$ kết thúc một phần lặp đầy đủ.
:::

::: example ex:nxt-bead-20 (Hạt thứ 20)
$20 \div 3 = 6$ dư 2. Vậy hạt 20 là hạt thứ hai của một phần lặp: màu tím. Hãy kiểm tra trong @fig:nxt-groups.
:::

::: example ex:nxt-white-beads (Bao nhiêu hạt trắng?)
Chiếc vòng 40 hạt có 13 phần lặp đầy đủ và thêm 1 hạt. Mỗi phần lặp có 1 hạt trắng, và hạt thêm là hạt tím. Vậy Kim cần 13 hạt trắng và $40 - 13 = 27$ hạt tím.
:::

Các ngày trong tuần cũng như vậy, với một phần lặp gồm 7 ngày. @fig:nxt-week cho thấy các ngày của hai tuần trên một dải băng.

::: figure fig:nxt-week {fig=s8-nxt-week width=1}
Hôm nay là thứ Hai. Các ngày sau hôm nay được đánh số 1, 2, 3, và cứ thế. Ngày ở sau thứ Hai 7 ngày lại là thứ Hai.
:::

::: example ex:nxt-days (Sau 30 ngày)
Hôm nay là thứ Hai. 30 ngày nữa là thứ mấy? $30 \div 7 = 4$ dư 2. Sau 4 tuần đầy đủ lại là thứ Hai. Rồi thêm 2 ngày: thứ Ba, thứ Tư. Vậy 30 ngày nữa là thứ Tư.
:::

::: pitfall pit:nxt-remainder-zero (Số dư bằng 0)
Lan tìm hạt 39: $39 \div 3 = 13$ dư 0. Bạn ấy nói: “Số dư là 0, nên không có hạt nào.” Nhưng hạt 39 vẫn ở đó. Nó là hạt cuối cùng của phần lặp thứ 13, nên nó màu trắng.
:::

## Trò chơi: Ở vị trí 50 là gì?

Một trò chơi cho hai người. Mỗi người có 12 viên gạch hoặc cúc áo có hai hoặc ba màu, và một cuốn sách để che chúng. Người A xếp một mẫu lặp lại sau cuốn sách và chỉ cho xem 6 vật đầu tiên. Người B nói phần lặp, và màu của vật thứ 50, bằng một phép chia. Sau đó người A xếp mẫu đủ dài để kiểm tra, hoặc đếm theo các phần lặp. Một câu trả lời đúng được một điểm. Rồi hai người đổi vai. Người đầu tiên có 5 điểm thắng. @fig:nxt-game cho thấy một lượt chơi.

::: figure fig:nxt-game {fig=s8-nxt-game width=1}
Một lượt chơi. Người A cho xem 6 viên gạch, và phần còn lại của mẫu nằm sau một cuốn sách. Phần lặp có 3 viên gạch, nên viên gạch 50 giống viên gạch thứ 2 của phần lặp.
:::

::: check chk:nxt-far
1. Hạt 25 của chiếc vòng cổ của Kim có màu gì? Hạt 33 thì sao?
2. Một mẫu có phần lặp là đỏ, xanh dương, xanh lá, vàng. Vật thứ 18 có màu gì?
3. Hôm nay là thứ Sáu. 15 ngày nữa là thứ mấy?
:::
