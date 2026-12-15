---
title: Bước đầu về phương trình vi phân
source: content/N1-calculus/17-differential-equations/index.md
source_hash: "034b742b"
translator: agent
reviewed_by: ""
---

Một tách trà nguội nhanh hơn khi nó nóng so với khi nó ấm. Một quần thể vi khuẩn tăng nhanh hơn khi nó lớn. Trong mỗi trường hợp, quy luật tự nhiên không cho chính đại lượng đó. Nó cho tốc độ thay đổi của đại lượng, biểu diễn qua chính đại lượng. Một phương trình loại này, giữa một hàm chưa biết và đạo hàm của nó, là một phương trình vi phân. @fig:ode-direction-field cho thấy một phương trình như vậy trông ra sao dưới dạng hình vẽ: tại mỗi điểm nó ấn định một hệ số góc, và một nghiệm là một đường cong đi theo các hệ số góc này.

::: figure fig:ode-direction-field {fig=n1-direction-field width=0.8}
Trường hướng của $y' = y - x$: tại mỗi điểm $(x, y)$ của lưới, một đoạn ngắn có hệ số góc $y - x$. Các đường cong là các nghiệm $y = x + 1 + Ce^x$ với $C = -1, -\tfrac12, -0.1, 0, 0.1, \tfrac12$. Đường thẳng $y = x + 1$ (nghiệm với $C = 0$) phân chia các nghiệm đi lên không bị chặn với các nghiệm đi xuống không bị chặn.
:::

Chương này dùng các công cụ của tập sách cho một loại bài toán mới. Phương trình $y' = ky$ có đúng các nghiệm $Ce^{kx}$, và một sự kiện này bao quát sự tăng trưởng, sự phân rã và lãi suất. Hai lớp phương trình cấp một có công thức nghiệm: các phương trình tách biến, với phương trình logistic cho một quần thể, và các phương trình tuyến tính, với một thừa số tích phân. Phương trình $y'' + y = 0$ của một lò xo có đúng các nghiệm $a \cos x + b \sin x$. Điều này cho một mô tả mới của hàm sin và hàm côsin. Sau đó đến định lý chính. Nếu vế phải thỏa mãn một điều kiện Lipschitz thì bài toán giá trị ban đầu có đúng một nghiệm trên một khoảng ngắn. Chứng minh xây dựng nghiệm như giới hạn của các phép lặp Picard, với sự hội tụ đều của Chương 14. Chương kết thúc với phương pháp Euler, đi theo các hệ số góc bằng những bước nhỏ. Ta chứng minh rằng sai số của nó không vượt quá một hằng số nhân với bước, và ta chạy một chương trình Go cho nó và cho phương pháp Heun.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ trường hướng của một phương trình $y' = f(x, y)$, và đọc ra hình dạng các nghiệm của nó từ đó;
- giải $y' = ky$, các phương trình tách biến và các phương trình tuyến tính cấp một, và dùng chúng cho sự tăng trưởng, sự phân rã, sự nguội đi và mô hình logistic;
- chứng minh rằng $a \cos x + b \sin x$ là tất cả các nghiệm của $y'' + y = 0$;
- phát biểu và chứng minh định lý Picard và Lindelöf, và bất đẳng thức Grönwall, và đưa ra một phương trình có nhiều hơn một nghiệm;
- tính nghiệm bằng phương pháp Euler và phương pháp Heun, và chặn sai số của phương pháp Euler.

## Kiến thức cần có

Bạn cần đạo hàm và các quy tắc của nó từ Chương 7, với quy tắc dây chuyền (@thm:chain-rule) và đạo hàm của hàm ngược (@thm:inverse-derivative). Từ Chương 8 bạn cần sự kiện một hàm có đạo hàm bằng không trên một khoảng là hằng số (@prop:zero-derivative-constant), dấu của đạo hàm (@prop:derivative-sign-monotone) và chặn Lipschitz (@prop:mvt-lipschitz). Bạn cần tích phân của một hàm liên tục (@thm:continuous-integrable, @thm:integral-properties) và định lý cơ bản của giải tích (@thm:ftc-first, @thm:ftc-second). Với định lý chính bạn cần sự hội tụ đều từ Chương 14 (@thm:uniform-limit-continuous, @thm:uniform-limit-integral, @thm:weierstrass-m-test). Định lý Taylor (@thm:taylor-lagrange) cho sai số của phương pháp Euler. Từ Chương 16 bạn cần $\exp$, $\ln$, $\sin$ và $\cos$ với các đạo hàm của chúng (@thm:exp-derivative, @def:log, @thm:sin-cos-derivatives).
