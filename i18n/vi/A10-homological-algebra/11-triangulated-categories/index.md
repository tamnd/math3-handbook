---
title: "Các phạm trù tam giác"
source: content/A10-homological-algebra/11-triangulated-categories/index.md
source_hash: "2734405f"
translator: agent
reviewed_by: ""
---

Còn lại gì của các hạt nhân và các dãy khớp khi các cấu xạ đồng luân là bằng nhau? Ngay cả một đơn cấu cũng có thể không còn là đơn cấu (@fig:tria-opening).

::: figure fig:tria-opening {fig=a10-tria-opening width=0.9}
Phép chiếu $\pi$ từ nón của $2\colon \mathbb{Z} \to \mathbb{Z}$, và hai lần phép chiếu này. Bên trái: không số nguyên $s$ nào thỏa $2s = 1$, nên $\pi$ khác $0$ trong phạm trù đồng luân. Bên phải: $s = 1$ thỏa $2s = 2$, nên ở đó $2\pi = 0$.
:::

Các hạt nhân mất đi, nhưng các tam giác còn lại. Chương này lấy chúng làm tiên đề, và dựng các thương mà Chương 12 cần cho phạm trù dẫn xuất.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu bốn tiên đề, và kiểm tra chúng cho phạm trù đồng luân bằng các công thức tường minh;
- dùng các dãy khớp dài của một tam giác, và tìm vật thứ ba của nó sai khác đẳng cấu;
- viết hình bát diện của hai cấu xạ hợp thành được;
- tính toán với các mái, và quyết định khi nào một mái bằng không;
- lập thương của một phạm trù tam giác theo một phạm trù con, và nói vật nào trở thành không;
- giải thích vì sao nón không là một hàm tử, và dùng một ống lồng thay cho một đối giới hạn.

## Kiến thức cần có

Bạn cần nón và phép xoay của nó từ Chương 2 (@def:lexh-cone, @thm:lexh-rotation), và phạm trù đồng luân từ Chương 1. Từ F6, chúng ta dùng các phạm trù cộng tính (@def:abc-additive), các hàm tử liên hợp và bổ đề Yoneda. Hai lập luận dùng @cor:resl-complex-projective và @thm:drvf-lim.
