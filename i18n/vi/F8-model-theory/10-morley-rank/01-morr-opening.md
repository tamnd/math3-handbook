---
title: "Một tập định nghĩa được lớn đến mức nào?"
source: content/F8-model-theory/10-morley-rank/01-morr-opening.md
source_hash: "c9c580a8"
translator: agent
reviewed_by: ""
---

Cho $\mathfrak{M}$ là một cấu trúc. Trong các tập định nghĩa được vô hạn, có những tập lớn hơn những tập khác, nhưng cỡ hiểu theo nghĩa bản số không cho thấy điều đó: một đường thẳng và một mặt phẳng trên $\mathbb{C}$ đều có $2^{\aleph_0}$ điểm. Ta tìm một số đo cho cỡ mà chỉ dùng chính các tập định nghĩa được.

Bắt đầu với ngôn ngữ rỗng và một tập vô hạn $M$. Các tập con định nghĩa được của nó là các tập hữu hạn và phần bù của chúng, tức là các tập có phần bù hữu hạn (dùng @thm:dfn-automorphism với các hoán vị của $M$ giữ cố định các tham số). Vậy $M$ có vô hạn tập con định nghĩa được, rời nhau và khác rỗng, chẳng hạn các điểm của nó. Nhưng hai tập con định nghĩa được vô hạn của $M$ luôn có điểm chung. Trong $M^2$ có nhiều chỗ hơn. Các cột $\{a\} \times M$ với $a \in M$ là vô hạn tập định nghĩa được, vô hạn và rời nhau.

Điều này gợi ra một quy tắc. Ta nói rằng một tập khác rỗng có cỡ ít nhất là $0$. Ta nói rằng $X$ có cỡ ít nhất là $n + 1$ nếu $X$ chứa vô hạn tập định nghĩa được rời nhau có cỡ ít nhất là $n$. Khi đó $M$ có cỡ ít nhất là $1$ và không có cỡ ít nhất là $2$, còn $M^2$ có cỡ ít nhất là $2$.

::: example ex:morr-opening-plane (Điểm, đường cong và mặt phẳng)
Xét trường $\mathbb{C}$. Một điểm chỉ chứa một tập khác rỗng, nên theo quy tắc, cỡ của nó là $0$. Đường thẳng $\mathbb{C}$ vô hạn, nên cỡ của nó ít nhất là $1$. Các tập con định nghĩa được của $\mathbb{C}$ hữu hạn hoặc có phần bù hữu hạn, như Chương 5 đã chứng minh. Hai tập có phần bù hữu hạn thì có điểm chung, nên $\mathbb{C}$ không có cỡ ít nhất là $2$.

Parabol $C_0 = \{(x, y) : y = x^2\}$ là ảnh của $\mathbb{C}$ qua đơn ánh định nghĩa được $x \mapsto (x, x^2)$. Ánh xạ này đưa các tập con định nghĩa được thành các tập con định nghĩa được, và đưa các tập rời nhau thành các tập rời nhau. Vậy parabol có cùng cỡ với đường thẳng. Các đường cong
$$ C_c = \{(x, y) : y = x^2 + c\} \qquad (c \in \mathbb{C}) $$
rời nhau, vì mỗi điểm chỉ ứng với một giá trị $c = y - x^2$. Vậy mặt phẳng có cỡ ít nhất là $2$. Mục 10.2 chỉ ra rằng nó không có cỡ ít nhất là $3$.
:::

Quy tắc này có thể gặp hai trục trặc, và cả hai đều có cách khắc phục.

*Quy tắc chỉ thấy các tham số trong mô hình.* Cho $E$ là một quan hệ tương đương trên $M$ có đúng một lớp cỡ $n$ với mỗi $n \geq 1$ và không có lớp nào khác. Mục 10.5 chỉ ra rằng mỗi tập con định nghĩa được của $M$ hữu hạn hoặc có phần bù hữu hạn, nên quy tắc không cho $M$ cỡ ít nhất là $2$. Nhưng một mở rộng sơ cấp nào đó của $M$ có một lớp vô hạn. Lớp này và phần bù của nó đều vô hạn. Cách khắc phục là đếm trong một mô hình có đủ phần tử, tức là một mô hình $\aleph_0$-bão hòa.

*Quy tắc có thể không dừng.* Trong $(\mathbb{Q}, <)$, khoảng $(0, 1)$ chứa các khoảng rời nhau $(\frac{1}{n+1}, \frac{1}{n})$ với $n \geq 1$. Mỗi khoảng này lại chứa vô hạn khoảng rời nhau, và cứ thế tiếp tục. Vậy $(0, 1)$ có cỡ ít nhất là $n$ với mỗi $n$. Cũng có những tập có cỡ ít nhất là $n$ với mỗi $n$ nhưng việc chia chúng thành các phần thì có kết thúc, sau một số bước lớn hơn mọi số tự nhiên. Cách khắc phục là đếm bằng các [[ordinal|số thứ tự]], và viết $\infty$ nếu không số thứ tự nào là đủ.

::: check chk:morr-opening

1. Cho $M$ là một tập vô hạn trong ngôn ngữ rỗng. Tìm vô hạn tập con định nghĩa được rời nhau của $M^3$ sao cho theo quy tắc, mỗi tập có cỡ ít nhất là $2$.
2. Dùng quy tắc, chỉ ra rằng đường tròn $x^2 + y^2 = 1$ trong $\mathbb{C}^2$ có cỡ ít nhất là $1$, và tìm một song ánh định nghĩa được từ đường tròn tới $\mathbb{C} \setminus \{0\}$.
3. Cho $E$ là một quan hệ tương đương trên $M$ có vô hạn lớp, và mọi lớp đều vô hạn. Chỉ ra rằng $M$ có cỡ ít nhất là $2$.
:::
