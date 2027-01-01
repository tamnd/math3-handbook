---
title: "Desargues, Pappus và tọa độ từ một vành chia"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/index.md
source_hash: "29b6a28b"
translator: agent
reviewed_by: ""
---

Lấy một cây thước và một tờ giấy, và đánh dấu hai điểm trên một đường thẳng là $0$ và $1$. Với các đường thẳng và các đường song song, bạn có thể cộng và nhân các điểm của đường thẳng đó. Hình vẽ dùng một điểm phụ, và trên giấy, kết quả không phụ thuộc vào điểm này. Trong mặt phẳng Moulton, kết quả có phụ thuộc, như @fig:dsrg-sum cho thấy. Vậy một mặt phẳng phải thỏa điều gì, nếu các điểm của nó phải hành xử như các số?

::: figure fig:dsrg-sum {fig=g25-dsrg-sum width=0.95}
Tổng của $A$ và $B$ trên trục $y$ với hai điểm phụ $P$ và $P'$. Trái: trên giấy, cả hai điểm phụ cho cùng một điểm $S$. Phải: trong mặt phẳng Moulton, các đường thẳng từ $P'$ gãy tại trục $x$, và $P'$ cho một điểm khác $S'$.
:::

Câu trả lời là hình Desargues. Nếu hình này luôn khép kín, thì ta có các số, và mặt phẳng là mặt phẳng trên một vành chia. Nếu hình Pappus luôn khép kín, thì các số này cũng giao hoán. Chương này chứng minh cả hai mệnh đề từ các tiên đề, và chứng minh rằng Pappus kéo theo Desargues. G2 đã phát biểu các định lý này và đã dùng chúng. Ở đây bạn thấy vì sao chúng đúng.

Công cụ là phép cộng tuyến có tâm của Chương 1. Một hình Desargues khép kín và một ánh xạ có một tâm và một trục là hai cách nhìn về cùng một sự vật. Vậy ta có thể thay các hình vẽ bằng các nhóm ánh xạ, và các nhóm này chứa các số.

## Mục tiêu

Sau chương này, bạn có thể:

- nối các điểm và tìm giao điểm của các đường thẳng trong mặt phẳng trên một vành chia, với mỗi vô hướng ở đúng phía của nó;
- chứng minh rằng một mặt phẳng có đủ mọi phép cộng tuyến có tâm có thể có ứng với một tâm và một trục cho trước khi và chỉ khi các hình Desargues ứng với tâm và trục đó khép kín;
- dựng một vành chia từ các phép tịnh tiến của một mặt phẳng, và chứng minh rằng mặt phẳng là $\mathbf{P}^2(D)$;
- cộng và nhân hai điểm của một đường thẳng bằng hình vẽ, và đọc các luật của vành từ các hình;
- chứng minh rằng mỗi mặt phẳng Pappus là mặt phẳng Desargues, với mọi vị trí đặc biệt của các tam giác;
- chuyển giữa hình và luật: Pappus và $ab = ba$, tiên đề Fano và $2 \ne 0$, đối ngẫu và vành đối.

## Kiến thức cần có

Từ Chương 1, chương này dùng các phép cộng tuyến có tâm (@def:plax-central, @prop:plax-determined), trục và tâm (@thm:plax-axis-centre), và nhóm các [[elation|phép elation]] có cùng một trục (@thm:plax-elation-group). Từ G2, chương dùng các mệnh đề về Desargues và Pappus trong @sec:rpp-desargues-pappus. Từ A6, chương dùng môđun và cơ sở trên một [[division-ring|vành chia]] (@thm:lmod-ibn-division), và định lý nói rằng một vành chia hữu hạn là một trường (@thm:csa-little-wedderburn). Các quaternion $\mathbb{H}$ là ví dụ chính của một vành không giao hoán. Bạn chỉ cần $i^2 = j^2 = k^2 = -1$ và $ij = k = -ji$.
