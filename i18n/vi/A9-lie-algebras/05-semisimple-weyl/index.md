---
title: "Các đại số nửa đơn và định lý Weyl về tính hoàn toàn khả quy"
source: content/A9-lie-algebras/05-semisimple-weyl/index.md
source_hash: "7ec381e6"
translator: agent
reviewed_by: ""
---

Trên mỗi môđun $V(m)$ của $\mathfrak{sl}_2$ từ Chương 2, phần tử $h$ tác động bằng một ma trận đường chéo và $e$ bằng một ma trận lũy linh (@fig:ssla-opening). Các ma trận phụ thuộc vào môđun, nhưng hai loại thì không. Ngoài ra, mọi môđun hữu hạn chiều của $\mathfrak{sl}_2$ trên $\mathbb{C}$ tách thành các môđun $V(m)$ (@prop:sltw-complete-reducibility).

::: figure fig:ssla-opening {fig=a9-ssla-opening width=0.8}
Các ma trận của $h$ và $e$ trên $V(3)$ trong cơ sở $v_0, v_1, v_2, v_3$. Ma trận của $h$ là đường chéo. Ma trận của $e$ có ba phần tử khác không ở phía trên đường chéo, nên $e^4 = 0$ ở đó.
:::

Chương này chỉ ra rằng cả hai sự kiện đúng cho mọi đại số Lie nửa đơn trên $\mathbb{C}$. Mỗi phần tử là tổng của một phần nửa đơn và một phần lũy linh, và mọi môđun hữu hạn chiều tôn trọng tổng này. Mọi môđun như vậy là một tổng trực tiếp của các môđun bất khả quy. Sự kiện thứ hai này là định lý Weyl, và chứng minh của nó dùng một toán tử, đó là phần tử Casimir.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm phân tích Jordan trừu tượng của một phần tử của một đại số Lie nửa đơn;
- tính cơ sở đối ngẫu của một cơ sở dưới một dạng vết, và phần tử Casimir của một môđun;
- chứng minh rằng phần tử Casimir giao hoán với tác động, và tìm con số mà nó tác động trên một môđun bất khả quy;
- chứng minh định lý Weyl, trước hết cho một môđun con có đối chiều $1$ rồi cho mọi môđun con;
- chỉ ra rằng một biểu diễn đưa các phần nửa đơn đến các phần nửa đơn và các phần lũy linh đến các phần lũy linh;
- chứng minh bổ đề thứ nhất của Whitehead, và tách một môđun của $\mathfrak{sl}_2$ thành các thành phần đẳng hình của nó;
- đưa ra các môđun không có phần bù khi thiếu một giả thiết của định lý.

## Kiến thức cần có

Từ Chương 1 bạn cần [[lie-module|môđun Lie]], [[irreducible-lie-module|môđun Lie bất khả quy]] và [[lie-derivation|phép suy dẫn]]. Từ Chương 2 bạn cần các môđun $V(m)$ của $\mathfrak{sl}_2$, được nhắc lại dưới đây. Từ Chương 3 bạn cần [[semisimple-lie-algebra|đại số Lie nửa đơn]]. Từ Chương 4 bạn cần [[trace-form|dạng vết]], [[killing-form|dạng Killing]], cả hai tiêu chuẩn Cartan, và định lý nói rằng mọi phép suy dẫn của một đại số nửa đơn là phép suy dẫn trong. Từ A2 bạn cần các cơ sở đối ngẫu (Chương 3) và [[jordan-chevalley-decomposition|phân tích Jordan-Chevalley]] (Chương 5). Từ A6 bạn cần [[semisimple-module|môđun nửa đơn]] và [[schur-lemma|bổ đề Schur]] (Chương 10).

## Quy ước

Mọi đại số Lie và mọi môđun đều hữu hạn chiều, trừ khi ta nói khác. Trường là $\mathbb{C}$ trong các kết quả chính, và mỗi phát biểu nêu tên trường của nó. Một môđun được gọi là tầm thường khi $L$ tác động lên nó bằng $0$. Một phần bù của một môđun con $W$ của $V$ luôn là một môđun con $U$ với $V = W \oplus U$.

Với $m \ge 0$, môđun $V(m)$ của $\mathfrak{sl}_2$ có cơ sở $v_0, \dots, v_m$ với $v_i = f^iv_0/i!$ và
$$ hv_i = (m - 2i)v_i, \qquad ev_i = (m - i + 1)v_{i-1}, \qquad fv_i = (i + 1)v_{i+1}, $$ {#eq:ssla-vm}
trong đó $v_{-1} = v_{m+1} = 0$. Theo @thm:sltw-classification các môđun này bất khả quy, và trên $\mathbb{C}$ mọi môđun bất khả quy hữu hạn chiều trên $\mathfrak{sl}_2$ đẳng cấu với đúng một môđun trong số đó. $V(0)$ là môđun tầm thường $\mathbb{C}$, $V(1)$ là $\mathbb{C}^2$, và $V(2)$ là môđun phụ hợp.
