---
title: "Phương trình tựa tuyến tính và phương pháp Leray-Schauder"
source: content/N11-elliptic-equations/11-quasilinear-equations/index.md
source_hash: "86e70df0"
translator: agent
reviewed_by: ""
---

Hãy nhúng hai vòng kim loại vào nước xà phòng, một vòng có bán kính $1$ và một vòng có bán kính $2$. Giữ chúng nằm ngang, vòng này ở trên vòng kia, với hai tâm trên một đường thẳng đứng. Giữa hai vòng có một màng xà phòng. Bây giờ nâng vòng nhỏ lên. Màng trở nên dốc hơn, nhất là ở gần vòng nhỏ. Ở độ cao $1.317$, màng thẳng đứng tại đó. Nếu tiếp tục nâng, không còn màng nào là đồ thị của một hàm trên miền giữa hai đường tròn.

::: figure fig:eql-three-films {fig=n11-eql-opening width=0.95}
Màng giữa hai vòng có bán kính $1$ và $2$, cắt bởi một mặt phẳng chứa trục. (a) Độ cao là $0.8$. (b) Độ cao là $\operatorname{arcosh} 2 = 1.317$, và màng thẳng đứng tại vòng nhỏ. (c) Độ cao là $1.6$. Vẫn có một màng, nhưng nó không còn là một đồ thị. Nó có một cổ hẹp hơn vòng nhỏ.
:::

Màng là đồ thị của nghiệm của một phương trình eliptic, nhưng các hệ số của phương trình này phụ thuộc vào nghiệm. Vì thế không định lý nào đã có cho biết rằng nghiệm tồn tại, và ví dụ hai vòng cho thấy nghiệm có thể không tồn tại. Điều gì quyết định việc này? Câu trả lời của chương này gói trong một từ: độ dốc. Nếu ta tìm được một cận cho $|\nabla u|$ *trước khi* biết nghiệm, thì các định lý của các Chương 5, 6 và 9 cho mọi cận còn lại. Sau đó một định lý điểm bất động của Leray và Schauder biến các cận này thành một nghiệm.

Trên một đĩa tròn, hay trên mọi miền trơn cong ra ngoài ở khắp nơi, ta có cận của độ dốc. Vậy mỗi sợi dây trơn phía trên biên của một miền như thế mang đúng một màng là đồ thị. Trong hình vành khăn, đường tròn trong cong theo hướng ngược lại, và ở đó độ dốc không có cận nào.

## Mục tiêu

Sau chương này bạn có thể:

- viết phương trình mặt cực tiểu dưới hai dạng và giải nó cho một màng giữa hai vòng;
- so sánh hai nghiệm của một phương trình tựa tuyến tính;
- biến một cận tiên nghiệm thành một nghiệm bằng định lý Leray-Schauder;
- tìm cận của độ dốc nhờ các mặt phẳng tại biên, và đưa cận này vào bên trong nhờ các bản tịnh tiến;
- giải thích định lý De Giorgi-Nash-Moser cho cận Hölder của gradient như thế nào;
- chứng minh rằng bài toán Dirichlet cho phương trình mặt cực tiểu có nghiệm trên một miền lồi đều;
- nêu hai lý do khiến một bài toán tựa tuyến tính có thể không có nghiệm;
- tính một màng bằng phương pháp Newton, và nhìn thấy qua các con số rằng không có nghiệm nào tồn tại.

## Kiến thức cần có

Từ N7: định lý điểm bất động Schauder (@thm:fred-schauder-fixed-point). Từ Chương 1: các hàm có giá trị biên bằng không (@prop:esb-zero-boundary). Từ Chương 2: định lý nhúng (@thm:esm-embedding) và bất đẳng thức Poincaré trên các hình cầu (@cor:esm-sobolev-poincare). Từ Chương 4: ánh xạ làm phẳng biên (@eq:edq-flatten). Từ Chương 5: nguyên lý cực đại yếu và mạnh (@thm:emx-weak, @thm:emx-strong). Từ Chương 6: tính compact trong các không gian Hölder (@prop:esc-compact), cách đặc trưng Campanato (@thm:esc-campanato), sự tồn tại nghiệm (@thm:esc-solvability) và các đạo hàm cấp cao hơn (@thm:esc-higher). Từ Chương 9: @lem:edg-caccioppoli và định lý De Giorgi-Nash-Moser (@thm:edg-holder).

Trong chương này, $U$ luôn là một tập con mở bị chặn của $\mathbb{R}^n$, và $g$ là hàm trên biên. Ta viết $W = \sqrt{1 + |\nabla u|^2}$. Như trong Chương 9, $G$ là một mật độ năng lượng, tức là một hàm của gradient. Ta ký hiệu $|M|$ là chuẩn toán tử của ma trận $M$. Một tập được gọi là *trơn* nếu biên của nó thuộc lớp $C^\infty$, và $C^\infty(\bar U)$ là không gian các hàm mà đạo hàm mọi cấp đều liên tục trên $\bar U$.
