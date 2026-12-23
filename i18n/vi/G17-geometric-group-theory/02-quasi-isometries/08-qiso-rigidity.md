---
title: "Tính cứng"
source: content/G17-geometric-group-theory/02-quasi-isometries/08-qiso-rigidity.md
source_hash: "5355d59f"
translator: agent
reviewed_by: ""
---

Ta có thể tìm lại được bao nhiêu phần của một nhóm từ hình dạng lớn của nó? Với một số nhóm, câu trả lời là: toàn bộ, sai khác các nhóm hữu hạn. Hiện tượng này được gọi là tính cứng tựa đẳng cự. Ta phát biểu một số kết quả mà không chứng minh. Trong bảng, $G$ là một nhóm hữu hạn sinh.

| $G$ tựa đẳng cự với | Khi đó | Nguồn |
| --- | --- | --- |
| $\mathbb{Z}^n$ | $G$ có một nhóm con chỉ số hữu hạn đẳng cấu với $\mathbb{Z}^n$ | [@gromov1981b]; [@drutukapovich2018, Chapter 16] |
| một nhóm tự do có hạng hữu hạn | $G$ có một nhóm con tự do chỉ số hữu hạn | [@drutukapovich2018, Chapter 20]; [@stallings1968]; [@dunwoody1985] |
| $\mathbb{H}^2$ hoặc $\pi_1(M_g)$, $g \geq 2$ | $G$ tác động hình học lên $\mathbb{H}^2$ | [@tukia1988]; [@gabai1992]; [@cassonjungreis1994] |
| $BS(1, n)$, $n \geq 2$ | $G$ có một nhóm con chuẩn tắc hữu hạn $N$ sao cho $G/N$ thông ước với $BS(1, n)$ | [@farbmosher1999] |
| $SL(2, \mathbb{Z}[i])$ | $G$ có một nhóm con chuẩn tắc hữu hạn $N$ sao cho $G/N$ thông ước với $PSL(2, \mathbb{Z}[i])$ | [@schwartz1995] |

Hàng cuối là một trường hợp của một định lý của Schwartz. Định lý đó đúng với mỗi dàn $\Gamma$ trong nhóm các phép đẳng cự của một không gian đối xứng $Y$ có hạng một, nếu $\Gamma \backslash Y$ không compact và $Y$ không phải là $\mathbb{H}^2$. Với $\mathbb{H}^2$ nó sai: nhóm $SL(2, \mathbb{Z})$ thuộc hàng thứ hai, cùng với mọi nhóm tự do có hạng hữu hạn ít nhất là $2$.

Các nhóm $BS(1, m)$ và $BS(1, n)$ với $m, n \geq 2$ chỉ tựa đẳng cự với nhau khi chúng thông ước với nhau. Điều này xảy ra khi và chỉ khi $m$ và $n$ là các lũy thừa của cùng một số nguyên [@farbmosher1998]. @fig:qiso-table cho thấy một số nhóm của cuốn sách này.

::: figure fig:qiso-table {fig=g17-qiso-table width=1.0}
Các nhóm hữu hạn sinh trong cuốn sách này, trong đó $K$ là chai Klein. Mỗi nét liền nối các nhóm thông ước với nhau. Nét đứt nối hai nhóm của @prop:qiso-wreath, là hai nhóm tựa đẳng cự với nhau mà không thông ước với nhau. Các nhóm trong các khung khác nhau không tựa đẳng cự với nhau.
:::

::: check chk:qiso-rigidity
1. Giả sử $G$ tựa đẳng cự với $\mathbb{Z}$. Hàng nào của bảng áp dụng được, và nó cho điều gì? Nhóm $G$ có nhất thiết đẳng cấu với $\mathbb{Z}$ không?
2. Hai nhóm $BS(1, 4)$ và $BS(1, 8)$ có tựa đẳng cự với nhau không? Hai nhóm $BS(1, 2)$ và $BS(1, 3)$ thì sao?
:::
