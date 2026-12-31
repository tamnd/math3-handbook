---
title: Bài toán của Sunzi
source: content/F12-history-of-mathematics/05-china-and-india/05-cnin-remainders.md
source_hash: "66f3a521"
translator: agent
reviewed_by: ""
---

Một cuốn sách số học ngắn mang tên Sunzi (theo Mikami là Sun-Tsŭ) có một bài toán mà ngày nay mọi cuốn sách về lý thuyết số đều nhắc lại. Mikami cho nó ở dạng này [@mikami1913, p. 32]:

> “Có những vật mà số lượng không biết. Chia lặp lại cho 3, số dư là 2; cho 5 số dư là 3; và cho 7 số dư là 2. Số đó sẽ là bao nhiêu?”

Mikami nói rằng niên đại của Sunzi “tiếc là không được biết” (p. 25). Dai Zhen (theo Mikami là Tai Chêng) lập luận từ các từ trong các bài toán, như “các tác phẩm Phật giáo”, rằng cuốn sách không cũ hơn Hoàng đế Ming của triều Han, người trị vì từ năm 58 tới năm 75 sau Công nguyên (pp. 25-26).

## Quy tắc và các con số của nó

Quy tắc trong văn bản dùng ba số cố định. Lấy 70 cho mỗi đơn vị của số dư khi chia cho 3, 21 cho mỗi đơn vị khi chia cho 5, và 15 cho mỗi đơn vị khi chia cho 7. Cộng lại, và bớt đi 105 nhiều lần nhất có thể (p. 32). Ở đây
$$ 2 \cdot 70 + 3 \cdot 21 + 2 \cdot 15 = 140 + 63 + 30 = 233, \qquad 233 - 2 \cdot 105 = 23, $$
và 23 là đáp số của văn bản. Mikami thêm rằng “Sun-Tsŭ như vậy đã hài lòng với một nghiệm duy nhất” (p. 32). Văn bản không nói 70, 21 và 15 từ đâu ra. Mikami ghi rằng quy tắc “không chỉ ra nó đã được tìm ra theo cách nào” (p. 65).

Ba số này có một tính chất đơn giản. Mỗi số cho số dư 1 khi chia cho môđun của chính nó và số dư 0 khi chia cho hai môđun kia:
$$ 70 = 2 \cdot 35 \equiv 1 \pmod 3, \qquad 21 \equiv 1 \pmod 5, \qquad 15 \equiv 1 \pmod 7. $$

::: proposition prop:cnin-sunzi-rule (Quy tắc của Sunzi) {lean="none: a direct check of congruences, which the text gives in three lines after the Chinese remainder theorem of F1"}
Cho $m_1, \dots, m_k$ nguyên tố cùng nhau từng đôi một, cho $M = m_1 \cdots m_k$, và với mỗi $i$ cho $e_i$ là một bội của $M/m_i$ với $e_i \equiv 1 \pmod{m_i}$. Khi đó với mọi số dư $r_1, \dots, r_k$, số
$$ x = r_1 e_1 + \dots + r_k e_k $$
thỏa mãn $x \equiv r_i \pmod{m_i}$ với mỗi $i$. Mọi nghiệm đều đồng dư với $x$ theo môđun $M$, và các số $e_i$ như vậy tồn tại.
:::

::: proof
Cố định $i$. Với $j \ne i$, $m_i$ chia hết $M/m_j$, nên $e_j \equiv 0 \pmod{m_i}$. Do đó $x \equiv r_i e_i \equiv r_i \pmod{m_i}$. Nếu $y$ là một nghiệm khác, mỗi $m_i$ chia hết $y - x$, và vì các $m_i$ nguyên tố cùng nhau từng đôi một, $M$ cũng chia hết hiệu này (@cor:pc-crt-many). Cuối cùng, $M/m_i$ nguyên tố cùng nhau với $m_i$, nên theo Bézout có $t_i$ với $t_i (M/m_i) \equiv 1 \pmod{m_i}$ (@thm:bezout). Đặt $e_i = t_i M/m_i$.
:::

Với Sunzi, $M = 105$ và $M/m_i = 35, 21, 15$. Các thừa số là $t_1 = 2$, vì $2 \cdot 35 = 70 \equiv 1 \pmod 3$, và $t_2 = t_3 = 1$, vì $21 \equiv 1 \pmod 5$ và $15 \equiv 1 \pmod 7$. Đây là dạng tổng quát của [[chinese-remainder-theorem|định lý phần dư Trung Hoa]] trong F1 (@thm:chinese-remainder), nơi @ex:pc-sunzi giải cùng bài toán này theo một con đường khác.

## Qin Jiushao và việc tìm số một

Bước mà quy tắc giấu đi là thừa số $t_i$. Trong @prop:cnin-sunzi-rule nó đến từ Bézout, và với các con số của Sunzi nó đủ nhỏ để đoán. Qin Jiushao (theo Mikami là Ch'in Chiu-shao) viết *Shushu jiuzhang* (theo Mikami là *Su-shu Chiu-chang*) năm 1247 (p. 63). Trong lời tựa, Qin nói rằng phương pháp của ông cho các bài toán như vậy không có trong Cửu chương toán thuật. Nó phát triển trong tay những người làm lịch hoặc các nhà thiên văn (p. 65).

Mikami chạy phương pháp của Qin trên bài toán của Sunzi (pp. 65-67). Các môđun 3, 5 và 7 cho các tích 35, 21 và 15 của hai môđun kia. Theo các môđun của chính chúng, các tích này cho số dư 2, 1 và 1. Ở chỗ số dư là 1, tích được dùng nguyên như thế. Ở chỗ không phải, một số nhân được tìm bằng *dayan qiuyi shu* (theo Mikami là *t'ai-yen chiu-i-shu*). Mikami dịch tên này là “phương pháp mở rộng lớn để tìm đơn vị” (p. 66). Với 35, phương pháp tìm ra $t = 2$ bằng các phép chia 3 cho 2 và 2 cho 1, và như vậy cho 70. Mikami cảnh báo rằng “Phần trên không phải là mô tả của chính Ch'in” (p. 67), nên các bước là lời kể của Mikami về phương pháp. Theo cách nói hiện đại, việc tìm $t$ với $tG \equiv 1 \pmod m$ là thuật toán Euclid mở rộng (@alg:extended-euclid) trên $G$ và $m$. @sec:cnin-kuttaka gặp cùng thuật toán này ở Ấn Độ.

Qin cũng cho phép các môđun có ước chung. Mikami kể lại quy tắc rằng một ước chung như vậy được bỏ đi khỏi mọi môđun trừ một, để hai môđun bất kỳ trở thành nguyên tố cùng nhau (p. 66).

*Phát biểu lại mất đi những gì.* @prop:cnin-sunzi-rule cho mọi nghiệm, nhưng Sunzi cho một số rồi dừng. Mệnh đề chứng minh rằng các số 70, 21 và 15 dùng được, nhưng văn bản cho chúng như những sự kiện và để nguồn gốc của chúng cho người đọc. Trong mệnh đề, $k$ môđun cũng dễ như ba, nhưng văn bản có một bài toán với các số cố định. Cuối cùng, bối cảnh bị mất. Qin gắn phương pháp tổng quát với những người làm lịch (p. 65), và một bài toán về “những vật” che giấu cách dùng đó.

::: check chk:cnin-remainders

1. Kiểm tra rằng $23$ cho các số dư 2, 3 và 2 khi chia cho 3, 5 và 7, và tìm nghiệm tiếp theo sau 23.
2. Tìm các số $e_1$, $e_2$, $e_3$ của @prop:cnin-sunzi-rule cho các môđun 4, 5 và 9.
3. Vì sao các môđun trong @prop:cnin-sunzi-rule phải nguyên tố cùng nhau từng đôi một? Cho hai môđun mà với chúng không tồn tại một số có số dư 1 khi chia cho môđun này và 0 khi chia cho môđun kia.

:::
