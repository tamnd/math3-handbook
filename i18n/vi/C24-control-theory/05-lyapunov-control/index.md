---
title: "Hàm Lyapunov và nguyên lý LaSalle"
source: content/C24-control-theory/05-lyapunov-control/index.md
source_hash: "a7dd87ed"
translator: agent
reviewed_by: ""
---

Chương 4 đã dựng các luật điều khiển từ phần tuyến tính của một hệ, và chúng có tác dụng gần một điểm cân bằng. Chương này dựng các luật điều khiển từ một hàm duy nhất của trạng thái. Một thanh treo trên một chiếc xe mà động cơ chỉ đẩy được một lực nhỏ. Năng lượng của thanh cho động cơ biết phải đẩy theo hướng nào, và thanh đu lên tới đỉnh.

::: figure fig:lyct-swing-up {fig=c24-lyct-swing-up width=0.8}
Quá trình đưa con lắc lên của Mục 5.6 trong mặt phẳng của góc $\theta$ và tốc độ góc $\theta'$, với $\theta = 0$ ở đỉnh. Nghiệm xuất phát gần trạng thái đứng yên ở đáy và xoắn ốc ra ngoài, với một điều khiển có độ lớn không quá $0.2$. Đường cong nét đứt là tập $E = 0$, tập này đi qua trạng thái đứng yên ở đỉnh, tức là $\theta = 0$ và $\theta = 2\pi$.
:::

Trước hết chương này đưa ra định lý Lyapunov và nguyên lý LaSalle cho mọi điểm xuất phát, cùng với một phản ví dụ khi hàm không tăng tới vô cùng. Chương chỉ ra rằng mỗi điểm cân bằng ổn định mũ đều có một hàm Lyapunov, và một hàm như vậy đo được vòng kín chịu được một sai số của mô hình lớn tới đâu. Các đầu vào xuất hiện cùng với tính ổn định từ đầu vào tới trạng thái. Sau đó một hàm đòi hỏi một điều khiển cho ta một luật điều khiển nhờ một công thức của Sontag, và phương pháp cuốn chiếu dựng các hàm như vậy. Định lý Brockett chỉ ra rằng có những hệ không có luật điều khiển liên tục nào làm ổn định. Chương kết thúc với các luật điều khiển giữ trạng thái trong một tập an toàn.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng một điểm cân bằng hút mọi điểm xuất phát, bằng một hàm Lyapunov không bị chặn theo bán kính và nguyên lý LaSalle, và giải thích vì sao cần điều kiện tăng tới vô cùng;
- dựng một hàm Lyapunov toàn phương cho một điểm cân bằng ổn định mũ, và dùng nó để chặn tác động của các sai số của mô hình;
- kiểm tra tính ổn định từ đầu vào tới trạng thái bằng một hàm Lyapunov, và ghép hai hệ thành một hệ nối tầng;
- dựng một luật điều khiển làm ổn định từ một hàm Lyapunov điều khiển, bằng công thức Sontag hoặc bằng phương pháp cuốn chiếu;
- quyết định bằng điều kiện Brockett rằng không có luật điều khiển liên tục nào ổn định hóa được một hệ;
- giữ trạng thái trong một tập bằng định lý Nagumo và một bộ lọc an toàn.

## Kiến thức cần có

Từ N4 bạn cần dòng và tính liên tục của nó (@def:exu-flow, @thm:exu-flow, @prop:dep-flow-continuous), nghiệm cực đại và hiện tượng bùng nổ (@thm:exu-maximal, @thm:exu-blowup), tập bất biến (@def:exu-invariant), sự phụ thuộc khả vi (@thm:dep-differentiable), bất đẳng thức Grönwall (@thm:dep-gronwall), và hàm mũ của một ma trận (@lem:lsys-exp-commute, @cor:jor-stability). Từ Chương 10 của N4 bạn cần các định nghĩa (@def:lyap-stable, @def:lyap-asymptotic), hàm Lyapunov và các định lý Lyapunov (@def:lyap-function, @thm:lyap-stability, @thm:lyap-asymptotic, @cor:lyap-linearization), phương trình Lyapunov (@thm:lyap-equation), nguyên lý LaSalle (@lem:lyap-limit-set, @thm:lyap-lasalle) và miền hút của @ex:lyap-basin. Từ N3 bạn cần định lý Brouwer (@thm:cmap-brouwer). Từ C4 bạn cần điểm gần nhất của một tập lồi (@thm:cvxs-projection). Từ Chương 1 bạn cần các hệ điều khiển, các điều khiển chấp nhận được và nghiệm của chúng (@def:fbck-control-system, @def:fbck-admissible, @def:fbck-solution, @thm:fbck-caratheodory, @prop:fbck-linear, @lem:fbck-gronwall). Bạn cũng cần ma trận Hurwitz (@def:fbck-hurwitz) và phản hồi (@def:fbck-feedback). Từ Chương 4 bạn cần phép ổn định hóa theo phần tuyến tính (@thm:stbz-linearization).
