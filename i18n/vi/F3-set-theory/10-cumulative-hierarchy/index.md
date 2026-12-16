---
title: Phân cấp tích lũy và nguyên lý phản chiếu
source: content/F3-set-theory/10-cumulative-hierarchy/index.md
source_hash: "cf426c36"
translator: agent
reviewed_by: ""
---

Hãy bắt đầu với tập rỗng. Lấy mọi tập con của những gì bạn đang có, rồi làm lại, siêu hạn lần. Tại mỗi giới hạn, gom mọi thứ đã dựng được. Các tập bạn thu được tạo thành các tầng $V_\alpha$ của phân cấp tích lũy, và @fig:cum-opening vẽ chúng thành chữ V. Chương này chỉ ra rằng, dưới tiên đề chính quy, mỗi tập xuất hiện ở một tầng nào đó. Vậy các tầng cho một bản đồ của toàn bộ vũ trụ các tập.

::: figure fig:cum-opening {fig=f3-cum-opening width=0.75}
Vũ trụ $V$ dưới dạng chữ V. Các số thứ tự chạy lên theo trục, và tầng $V_\alpha$ là phần nằm dưới mức $\alpha$. Các tầng lớn dần theo $\alpha$, và mỗi tập nằm trong một tầng nào đó.
:::

Mục 10.1 định nghĩa các tầng và tìm lực lượng của chúng với các chỉ số nhỏ; $V_\omega$ là tập các tập hữu hạn di truyền của Chương 1. Mục 10.2 định nghĩa hạng của một tập, tức là tầng mà tập đó xuất hiện lần đầu, và Mục 10.3 biến tiên đề chính quy thành một nguyên lý quy nạp và đệ quy theo $\in$. Mục 10.4 đặt các hệ số của Chương 2 vào phân cấp. Mục 10.5 chỉ ra rằng $V_\kappa$ là một mô hình của ZFC khi $\kappa$ là một bản số không đạt tới được, nên ZFC không thể chứng minh rằng những bản số như thế tồn tại. Mục 10.6 chứng minh nguyên lý phản chiếu: mỗi công thức đúng trong $V$ thì đúng trong một tầng nào đó. Mục 10.7 cho các tên Mathlib.

## Mục tiêu

Sau chương này bạn có thể:

- tính các tầng $V_n$ với $n$ nhỏ, cùng với lực lượng và mã Ackermann của chúng, bằng @alg:cum-stage;
- chứng minh rằng mỗi tầng là bắc cầu, và rằng tiên đề chính quy đặt mỗi tập vào một tầng nào đó;
- tính hạng và bao đóng bắc cầu của một tập, bằng tay và bằng @alg:cum-rank và @alg:cum-transitive-closure;
- chứng minh các phát biểu về mọi tập bằng quy nạp theo $\in$, và định nghĩa hàm bằng đệ quy theo $\in$;
- tìm tầng của $\omega$, $\mathbb{R}$ và $\mathcal{P}(\mathbb{R})$, và chỉ ra rằng $V_{\omega + \omega}$ là một mô hình của các tiên đề Zermelo nhưng không phải của tiên đề thay thế;
- chứng minh rằng $V_\kappa$ là một mô hình của ZFC với $\kappa$ không đạt tới được, và giải thích vì sao ZFC không chứng minh được rằng $\kappa$ tồn tại;
- phát biểu và chứng minh nguyên lý phản chiếu, và suy ra rằng ZFC không có tập tiên đề hữu hạn nào;
- đọc các tên Mathlib `ZFSet.vonNeumann`, `ZFSet.rank`, `ZFSet.inductionOn` và `Cardinal.IsInaccessible`.

## Kiến thức cần có

Bạn cần các tiên đề của Chương 1, đặc biệt là tiên đề chính quy (@def:zfc-foundation, @def:zfc-replacement), và các tập hữu hạn di truyền cùng với mã Ackermann của chúng (@def:zfc-hereditarily-finite, @thm:zfc-ackermann). Bạn cần tập bắc cầu và cặp từ Chương 2 (@def:zrel-transitive, @def:zrel-kuratowski-pair). Bạn cần số thứ tự từ Chương 3 (@def:wo-ordinal, @def:wo-limit), và đệ quy theo các quan hệ bị chặn dưới tốt từ Chương 4 (@thm:tfr-recursion, @thm:tfr-recursion-wf, @prop:tfr-epsilon-well-founded). Từ Chương 6 và Chương 8, bạn cần các số beth, bản số chính quy và bản số giới hạn mạnh (@def:crd-beth, @def:cof-regular, @def:cof-strong-limit). Mục 10.5 phát biểu định lý bất toàn thứ hai của Gödel từ F2 (@thm:inc-second).
