---
title: "Phương pháp điểm trong"
source: content/C4-optimization/09-interior-point/index.md
source_hash: "2ff7b1ce"
translator: agent
reviewed_by: ""
---

Phương pháp đơn hình của Chương 5 giải bài toán khẩu phần @eq:lpsx-diet bằng cách đi dọc theo các cạnh của miền chấp nhận được, từ đỉnh này sang đỉnh khác. Mỗi phép xoay đều rẻ, nhưng với quy tắc Dantzig số phép xoay có thể tăng theo hàm mũ với cỡ của bài toán (@prop:lpsx-klee-minty). Chương này giải cùng bài toán đó từ bên trong. Một phương pháp của chương này bắt đầu tại $x = (1, 1)$, một điểm thậm chí không chấp nhận được, và sau $6$ bước Newton khe đối ngẫu của nó xuống dưới $10^{-8}$ (`TestDiet`). @fig:ipm-opening cho thấy hai con đường.

::: figure fig:ipm-opening {fig=c4-ipm-opening width=1}
Hai con đường tới đỉnh tối ưu $(1, 2)$ của bài toán khẩu phần. Miền tô màu chứa các khẩu phần chấp nhận được. Mũi tên nét đứt là một lần chạy phương pháp đơn hình từ đỉnh $(6, 0)$ qua $(\frac32, \frac32)$. Đường cong màu nhấn là đường trung tâm của @sec:ipm-path-following, đi xuống từ vô cùng tới $(1, 2)$. Các điểm đen là các điểm lặp của phương pháp gốc-đối ngẫu của @sec:ipm-primal-dual từ $x_0 = (1, 1)$: điểm thứ hai là $(0.963, 1.940)$, và các điểm sau nằm chồng lên $(1, 2)$.
:::

Ý tưởng là thay một ràng buộc cứng bằng một ràng buộc mềm. Một hàm phạt tính một cái giá cho mỗi lần vi phạm một ràng buộc, còn một hàm chắn tính một cái giá cho việc đến gần biên. Cả hai biến một bài toán có ràng buộc thành một họ các bài toán trơn không có ràng buộc, và phương pháp Newton của Chương 8 giải các bài toán này. Khi một tham số tăng, nghiệm của các bài toán trơn dịch chuyển về nghiệm của bài toán có ràng buộc, dọc theo một đường cong. Nghệ thuật là bám theo đường cong này với ít bước Newton.

@sec:ipm-penalty cộng bình phương độ vi phạm các ràng buộc vào hàm mục tiêu. @sec:ipm-augmented thêm một số hạng nhân tử, nhờ đó không cần một tham số phạt lớn. @sec:ipm-barrier thay các bất đẳng thức bằng một hàm chắn logarit và định nghĩa đường trung tâm, mà mỗi điểm của nó mang theo một chứng nhận cho khe của chính nó. @sec:ipm-self-concordance đưa ra lớp hàm mà với chúng phương pháp Newton trên một hàm chắn có một cận cho số bước không phụ thuộc vào hệ tọa độ. @sec:ipm-path-following bám theo đường trung tâm của một quy hoạch tuyến tính với số bước tăng như $\sqrt n$. @sec:ipm-primal-dual biến điều này thành phương pháp thực hành của Mehrotra. @sec:ipm-conic mở rộng các phương pháp cho nón bậc hai và cho quy hoạch nửa xác định. Mục Liên hệ ở cuối chương xét hệ tuyến tính của mỗi bước, mà C3 giải.

Các chương trình nằm trong `examples/C4/interior/` và dùng lại `examples/C4/newton/` từ Chương 8 và `examples/C4/simplex/` từ Chương 5. Mỗi hình được vẽ bởi một chương trình trong `figs/C4/`, chương trình này kiểm tra các con số của hình.

## Mục tiêu

Sau chương này bạn có thể:

- giải một bài toán có ràng buộc đẳng thức bằng phương pháp phạt bậc hai và bằng phương pháp nhân tử, và giải thích vì sao phương pháp thứ hai không cần tham số phạt lớn;
- viết hàm chắn logarit của một tập bất đẳng thức, tính các điểm của đường trung tâm, và chặn khe của mỗi điểm bởi $m/t$;
- kiểm tra một hàm có tự tương hợp hay không, và dùng tính chất này để chặn số bước Newton của mỗi lần định tâm;
- phát biểu và chứng minh cận $O(\sqrt n \log(\mu_0/\varepsilon))$ của phương pháp bước ngắn cho quy hoạch tuyến tính;
- chạy phương pháp dự báo-hiệu chỉnh của Mehrotra, kể cả từ một điểm không chấp nhận được;
- viết một bài toán dưới dạng quy hoạch nón bậc hai hoặc quy hoạch nửa xác định, và lập bài toán đối ngẫu của nó;
- giải hệ Newton của một bước bằng hệ phương trình chuẩn và phân tích Cholesky.

## Kiến thức cần có

Bạn cần Chương 3: các điều kiện KKT @eq:kkt-conditions với hàm Lagrange @eq:kkt-lagrange-function, và điều kiện Slater (@def:kkt-slater). Bạn cần Chương 4: hàm đối ngẫu (@def:ldual-dual-function) và đối ngẫu yếu (@thm:ldual-weak). Bạn cần Chương 5: dạng chuẩn @eq:lpsx-standard, bài toán đối ngẫu của nó @eq:lpsx-dual và khe @eq:lpsx-gap. Bạn cần Chương 8: phương pháp Newton tắt dần (@alg:qnwt-damped-newton) và độ giảm Newton (@def:qnwt-decrement). Từ A1 bạn cần [[cholesky-factorization|phân tích Cholesky]] (@def:cholesky-factorization), và từ A2 định lý Courant-Fischer (@thm:man-courant-fischer) và căn bậc hai của các ma trận nửa xác định dương (@thm:spec-square-root).
