---
title: Nhóm đơn như những viên gạch
source: content/A3-groups/09-composition-series/05-jh-simple.md
source_hash: "1407abc2"
translator: agent
reviewed_by: ""
---

Theo @prop:jh-existence và @thm:jh-jordan-holder, mọi nhóm hữu hạn đều có một danh sách nhân tử hợp thành được xác định tốt, và mỗi nhân tử là một nhóm đơn. Các nhóm đơn đóng vai trò của các số nguyên tố, và một nhóm hữu hạn được xây từ chúng theo từng lớp. Vậy có hai câu hỏi cần đặt ra trước: những nhóm hữu hạn nào là đơn, và các nhóm đơn có thể được ghép lại với nhau như thế nào?

## Các nhóm đơn đã gặp

Một nhóm abel là đơn khi và chỉ khi nó là nhóm cyclic cấp nguyên tố (@sec:alt-simplicity). Vậy các nhân tử hợp thành abel là các nhóm $\mathbb{Z}/p$. Các nhóm đơn khác đã gặp trong tập này là như sau.

1. Các nhóm thay phiên $A_n$ với $n \geq 5$ (@thm:alt-an-simple). Nhóm nhỏ nhất là $A_5$, cấp 60.
2. Nhóm $\mathrm{GL}_3(\mathbb{F}_2)$ cấp 168 của @sec:syl-matrix. Nó là đơn, dù ta không chứng minh điều đó ở đây. Nó là nhóm đối xứng của mặt phẳng Fano, và nó đẳng cấu với nhóm $\mathrm{PSL}_2(\mathbb{F}_7)$ gồm các ma trận $2 \times 2$ có định thức 1 trên $\mathbb{F}_7$, trong đó $M$ và $-M$ được đồng nhất.

Một nhóm mà mọi nhân tử hợp thành đều có cấp nguyên tố được xây từ các mảnh abel. Chương 10 gọi các nhóm như thế là giải được, và chứng minh rằng $S_4$ giải được còn $S_5$ thì không. Nhân tử $A_5$ của $S_5$ là vật cản, và Tập A5 dùng nó để chứng minh rằng phương trình tổng quát bậc 5 không giải được bằng căn thức.

## Phân loại

Các nhóm đơn hữu hạn đã được biết hết. Mọi nhóm đơn hữu hạn là một trong các nhóm sau [@wilson2009]:

1. một nhóm cyclic $\mathbb{Z}/p$ cấp nguyên tố;
2. một nhóm thay phiên $A_n$ với $n \geq 5$;
3. một nhóm kiểu Lie, thuộc một trong 16 họ vô hạn các nhóm ma trận trên trường hữu hạn, chẳng hạn các nhóm $\mathrm{PSL}_n(\mathbb{F}_q)$;
4. một trong 26 nhóm lẻ tẻ, không thuộc họ nào trong các họ trên.

Chứng minh của sự phân loại này chiếm nhiều nghìn trang tạp chí, của nhiều tác giả, và ta không dùng nó trong sách này. Hai họ đầu tiên của nó là các họ của tập này. Nhóm $\mathrm{GL}_3(\mathbb{F}_2)$ ở trên thuộc họ thứ ba, dưới dạng $\mathrm{PSL}_3(\mathbb{F}_2)$.

## Ghép các mảnh lại với nhau

Các nhân tử hợp thành không xác định nhóm (@fig:jh-factor-bars). Ngay cả với hai nhân tử, các khả năng cũng khác nhau. Các nhóm $\mathbb{Z}/4$ và $\mathbb{Z}/2 \times \mathbb{Z}/2$ đều có các nhân tử $\mathbb{Z}/2, \mathbb{Z}/2$. Các nhóm $\mathbb{Z}/6$ và $S_3$ đều có các nhân tử $\mathbb{Z}/2, \mathbb{Z}/3$. Và $S_5$ và $A_5 \times \mathbb{Z}/2$ đều có các nhân tử $\mathbb{Z}/2, A_5$.

Vậy việc nghiên cứu các nhóm hữu hạn có hai phần: các nhóm đơn, và các cách xây một nhóm $G$ từ một nhóm con chuẩn tắc $N$ và một nhóm thương $G/N$. Chương 7 đã xây các nhóm như thế dưới dạng tích trực tiếp và tích nửa trực tiếp. Chương 12 liệt kê mọi nhóm cấp nhỏ hơn hoặc bằng 15, việc này dùng cả hai phần ở quy mô nhỏ.

::: check chk:jh-simple
1. Những nhóm hữu hạn nào có đúng một nhân tử hợp thành?
2. Tìm các nhân tử hợp thành của $S_5 \times \mathbb{Z}/6$.
3. Tìm hai nhóm không đẳng cấu mà đều có các nhân tử hợp thành $\mathbb{Z}/3, \mathbb{Z}/3$.
:::
