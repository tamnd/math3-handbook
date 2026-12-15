---
title: Các điểm nằm giữa các đường kẻ
source: content/S8-patterns-rules-and-data/05-points-on-a-grid/05-pog-between.md
source_hash: "085dc893"
translator: agent
reviewed_by: ""
---

Một điểm không nhất thiết phải nằm ở nơi hai đường kẻ cắt nhau. Ở @fig:pog-between, điểm $A$ nằm chính giữa 2 và 3 theo chiều ngang, trên đường kẻ lên 1. Vậy tọa độ của nó là $(2.5, 1)$. Tọa độ có thể là số thập phân hay phân số, như trên tia số.

::: figure fig:pog-between {fig=s8-pog-between width=0.8}
Các điểm nằm giữa các đường kẻ: $A(2.5, 1)$, $B(1, 3.5)$ và $C(4.5, 2.5)$. Điểm $M(3, 4)$ nằm chính giữa $(1, 4)$ và $(5, 4)$.
:::

Điểm $C$ nằm chính giữa hai đường kẻ đi lên và chính giữa hai đường kẻ nằm ngang. Tọa độ của nó là $(4.5, 2.5)$, và nó nằm ở tâm một ô của lưới.

::: example ex:pog-halfway (Điểm chính giữa)
Các điểm $(1, 4)$ và $(5, 4)$ nằm trên một đường kẻ nằm ngang. Số nằm chính giữa 1 và 5 là 3, vì $1 + 5 = 6$ và $6 \div 2 = 3$. Vậy điểm chính giữa là $M(3, 4)$, như ở @fig:pog-between. Kiểm tra: nó cách mỗi đầu 2 ô.
:::

::: pitfall pit:pog-half-square (Một nửa ở sai phía)
Ben đánh dấu $(2.5, 1)$ ở sang ngang 2 và lên 1.5. Phần một nửa thuộc về tọa độ thứ nhất, nên nó đi theo chiều ngang. Điểm đó nằm chính giữa 2 và 3 theo chiều ngang, trên đường kẻ lên 1.
:::

## Trò chơi: Tàu bí mật

Mỗi người cần giấy kẻ ô vuông và một cái bút chì, và cần hai người chơi.

1. Mỗi người chơi vẽ hai lưới từ 0 đến 6 theo chiều ngang và chiều lên: một lưới cho các con tàu của mình, và một lưới cho các phát bắn của mình. @fig:pog-ships cho thấy hai lưới đó.
2. Mỗi người chơi giấu 3 con tàu trên các điểm giao nhau của lưới của mình: một tàu 3 điểm, một tàu 2 điểm và một tàu 1 điểm. Mỗi con tàu nằm trên một đường thẳng, nằm ngang hoặc đi lên. Đừng cho người kia xem lưới của bạn.
3. Lần lượt bắn. Hãy nói một điểm, chẳng hạn “$(4, 2)$”. Người chơi kia nói “trúng” nếu một con tàu của mình nằm ở điểm đó, hoặc “trượt” nếu không.
4. Đánh dấu mỗi phát bắn lên lưới các phát bắn của bạn: một dấu nhân cho phát trúng và một vòng tròn cho phát trượt.
5. Người đầu tiên bắn trúng mọi điểm của các con tàu của người kia là người thắng.

::: figure fig:pog-ships {fig=s8-pog-ships width=1}
Một ván “Tàu bí mật” đang chơi dở. (a) Các con tàu của Kim. (b) Các phát bắn của Kim vào tàu của Ben, với dấu nhân cho phát trúng và vòng tròn cho phát trượt.
:::

::: check chk:pog-between
1. Đánh dấu các điểm $(0.5, 2)$, $(3, 1.5)$ và $(5.5, 5.5)$.
2. Tìm điểm chính giữa $(2, 3)$ và $(2, 9)$.
3. Ở @fig:pog-ships (b), Kim đã bắn trúng ở $(4, 2)$ và $(4, 3)$. Tiếp theo bạn ấy nên thử những điểm nào? Hãy giải thích.
:::
