---
title: "Các đường chính tắc và xích trên các cặp ghép"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/index.md
source_hash: "44096c7c"
translator: agent
reviewed_by: ""
---

Chương 10 đã biến một bộ lấy mẫu tốt thành một bộ đếm tốt. Chương này dựng bộ lấy mẫu cho các cặp ghép. Đó là một xích Markov thêm, xóa và trượt mỗi lần một cạnh, và phần khó là chứng minh rằng nó trộn trong thời gian đa thức. Các phép ghép cặp, công cụ của Chương 9, không cho một cận tốt ở đây. Chúng ta dùng một công cụ mới, phương pháp các đường chính tắc.

::: figure fig:canp-cube {fig=d15-canp-cube width=0.9}
Bên trái: hình lập phương $\{0, 1\}^3$, trong đó một lộ trình sửa các bit từ trái sang phải. Mỗi cạnh trong $12$ cạnh mang các lộ trình của $4$ cặp có thứ tự theo mỗi chiều. Bên phải: $4$ lộ trình dùng cạnh có hướng từ $000$ đến $010$. Chúng bắt đầu tại $000$ hoặc $100$ và kết thúc tại $010$ hoặc $011$.
:::

Ý tưởng nằm gọn trong một hình vẽ. Hãy chọn một lộ trình giữa mỗi cặp trạng thái, và đếm xem có bao nhiêu lộ trình dùng mỗi bước chuyển của xích. Nếu không bước chuyển nào mang quá nhiều lộ trình thì xích không có lối đi hẹp nào, và nó trộn nhanh. Dạng Dirichlet của xích biến số đếm này thành một cận của khe phổ. Với xích trên các cặp ghép, một cách mã hóa khéo léo chặn số đếm này: mỗi lộ trình đi qua một bước chuyển được đặt tên bằng một cặp ghép. Cùng phương pháp đó chứng minh rằng xích của Broder trên các cặp ghép hoàn hảo và gần hoàn hảo trộn nhanh khi các cặp ghép gần hoàn hảo không quá nhiều. Điều này đúng với các đồ thị hai phía dày, và nó thất bại với một chuỗi các lục giác. Chương 12 sửa thất bại này.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết khe phổ của một xích khả nghịch dưới dạng tỉ số nhỏ nhất của dạng Dirichlet của xích với phương sai, và biến khe phổ của một xích lười thành một cận của thời gian trộn của nó;
- chọn các đường chính tắc cho một xích, tính độ tắc nghẽn của chúng, và chứng minh rằng nghịch đảo của khe phổ không quá độ tắc nghẽn nhân với độ dài của đường dài nhất;
- định nghĩa mô hình monome-đime và xích của Jerrum và Sinclair, và chứng minh rằng xích này khả nghịch;
- chứng minh rằng xích này trộn trong thời gian đa thức theo kích thước của đồ thị và theo hoạt độ, bằng một cách mã hóa đơn ánh của các đường chính tắc;
- đếm gần đúng các cặp ghép của một đồ thị bất kỳ, bằng một dãy các hoạt độ và bộ ước lượng tích;
- phát biểu và chứng minh cận cho xích của Broder theo tỉ số giữa số cặp ghép gần hoàn hảo và số cặp ghép hoàn hảo, và đếm các cặp ghép hoàn hảo của các đồ thị hai phía dày;
- đưa ra một đồ thị hai phía mà tỉ số này tăng theo hàm mũ.

## Kiến thức cần có

Từ P4 Chương 4, bạn cần [[lazy-chain|các xích lười]] (@def:mixt-lazy), [[mixing-time|thời gian trộn]] (@def:mixt-mixing-time), [[spectral-gap-chain|khe phổ]] và [[relaxation-time|thời gian hồi phục]] (@def:mixt-spectral-gap, @def:mixt-relaxation-time, @lem:mixt-eigenvalues-range, @thm:mixt-spectral-bounds), và [[chain-conductance|độ dẫn]] cùng với bất đẳng thức Cheeger (@def:mixt-conductance, @thm:mixt-cheeger). Từ P1 Chương 12, bạn cần [[reversible-chain|các xích khả nghịch]] và cân bằng chi tiết (@prop:detailed-balance-stationary). A1 Chương 12 cho định lý phổ (@thm:spectral-real) và [[rayleigh-quotient|thương Rayleigh]] (@thm:rayleigh). D1 Chương 12 cho [[matching|các cặp ghép]], [[perfect-matching|các cặp ghép hoàn hảo]] và định lý Hall (@thm:hall). Từ Chương 10, bạn cần [[product-estimator|bộ ước lượng tích]] (@thm:cntg-product-estimator) và [[median-trick|mẹo trung vị]] (@prop:bins-median-trick). Mỗi thuật toán của chương này là một [[monte-carlo-algorithm|thuật toán Monte Carlo]] theo nghĩa của Chương 1. D14 Chương 7 định nghĩa vĩnh thức và các sơ đồ xấp xỉ bằng ngôn ngữ của độ phức tạp, và chúng tôi định nghĩa lại những gì chúng tôi dùng.
