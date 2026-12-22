---
title: "Nguyên lý cực đại cho các toán tử tổng quát"
source: content/N11-elliptic-equations/05-maximum-principles/index.md
source_hash: "e9e671b4"
translator: agent
reviewed_by: ""
---

Trong một căn phòng không có lò sưởi, nơi ấm nhất là ở một bức tường. Đây là nguyên lý cực đại cho $-\Delta u = 0$. Bây giờ giả sử một vật liệu trong phòng sinh nhiệt, và nơi nào ấm hơn thì sinh nhiều nhiệt hơn: $-u'' = \mu u + 1$ trên một thanh $(0, 1)$ có hai đầu lạnh. Với $\mu$ nhỏ, nhiệt độ dương ở bên trong. Với $\mu = 12$, phương trình vẫn có một nghiệm, nhưng nghiệm này âm ở mọi nơi, dù tại mỗi điểm đều có nhiệt được sinh ra. Điều gì đã mất đi giữa $\mu = 8$ và $\mu = 12$?

::: figure fig:emx-opening {fig=n11-emx-opening width=0.95}
Nghiệm của $-u'' - \mu u = 1$ trên $(0, 1)$ với $u(0) = u(1) = 0$. Với $\mu > 0$, đó là $u = \frac1\mu \big( \cos(\sqrt\mu \, (x - \frac12)) / \cos \frac{\sqrt\mu}2 - 1 \big)$. (a) $\mu = 0$ và $\mu = 8$: dương, với các giá trị $0.125$ và $0.677$ ở chính giữa. (b) $\mu = 12$: âm, với giá trị $-0.602$ ở chính giữa. Ở khoảng giữa, tại $\mu = \pi^2$, không có nghiệm.
:::

Một nguyên lý cực đại chặn một nghiệm bằng các giá trị biên của nó mà không cần công thức của nghiệm. Ta chứng minh nguyên lý này cho các toán tử có hệ số biến thiên, có một số hạng trôi và một số hạng $cu$. Dấu của $c$ là điều quyết định. Sau đó ta dùng nguyên lý này cho tính duy nhất, cho các cận của $u$ và $\nabla u$, cho tính đối xứng, và cho sự tồn tại nghiệm của các phương trình phi tuyến.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh nguyên lý cực đại yếu và mạnh, và nói dấu của $c$ có vai trò gì trong mỗi bước;
- chặn một nghiệm bằng một hàm so sánh mà bạn xây dựng, và chặn gradient của nghiệm bằng phương pháp Bernstein;
- cứu nguyên lý này khi $c < 0$ trong các miền mỏng, trong các miền nhỏ, và ở nơi có một nghiệm trên dương;
- chứng minh tính duy nhất của nghiệm yếu khi có một số hạng trôi bị chặn;
- chứng minh bằng các mặt phẳng di động rằng các nghiệm dương trong một hình cầu là các hàm xuyên tâm;
- giải một phương trình phi tuyến giữa một nghiệm dưới và một nghiệm trên, trên giấy và trên một lưới.

## Kiến thức cần có

Từ N9: nguyên lý cực đại và bổ đề Hopf cho toán tử Laplace (@thm:plp-strong-maximum, @thm:plp-hopf), thế vị Newton (@thm:pgn-newtonian), và hàm riêng thứ nhất (@prop:psv-first). Từ các Chương 1 đến 3: phép cắt cụt (@lem:esb-truncation, @prop:esb-zero-rules), bất đẳng thức @thm:esm-sobolev, nghiệm yếu (@def:ewk-weak-solution) và định lý luân phiên Fredholm (@thm:ewk-fredholm). Bạn đọc bỏ qua @sec:emx-strong và @sec:emx-negative chỉ cần từ hai mục đó @cor:emx-positive, @lem:emx-volume cùng với chứng minh, và @prop:emx-small-volume cùng với nhận xét sau đó. Hai kết quả cuối chỉ dùng các Chương 1 đến 3.

$U$ là một tập con mở khác rỗng của $\mathbb{R}^n$, và $V \Subset U$ nghĩa là $\bar V$ là một tập con compact của $U$. Chuẩn của $L^2(U)$ là $\lVert \cdot \rVert$, và $|E|$ là độ đo của một tập $E$. Ta viết $u_+ = \max(u, 0)$ và $u_- = \max(-u, 0)$, nên $u = u_+ - u_-$. Với một hệ số trôi bị chặn $b$, ta viết $\lVert b \rVert_\infty$ cho cận trên đúng của $|b|$ trong $U$. Các số $a_0$ và $a_1$ là các cận của tính eliptic trong @eq:ewk-elliptic, và $\lambda_1$ là trị riêng Dirichlet thứ nhất của $-\Delta$ trong $U$.
