---
title: "Vượt ra ngoài các phép dời hình"
source: content/G26-convex-geometry/12-valuations/08-vltn-beyond.md
source_hash: "1fa2d45f"
translator: agent
reviewed_by: ""
---

Định lý Hadwiger cần tính bất biến qua các phép quay. Nếu ta chỉ giữ lại các phép tịnh tiến, thì không gian các hàm định giá liên tục trở thành vô hạn chiều, và không có danh sách hữu hạn nào mô tả được nó. Hai kết quả cho biết hình dạng của không gian này: một phân tích thành các phần thuần nhất, và một họ trù mật các thể tích hỗn hợp. Ta phát biểu cả hai và không chứng minh kết quả nào. Một kết quả thứ ba chuyển định lý Hadwiger từ không gian sang mặt cầu.

::: theorem thm:vltn-mcmullen (Phân tích McMullen) {lean="none: Mathlib không có hàm định giá trên các vật thể lồi"}
Cho $\mu$ là một hàm định giá liên tục, bất biến qua phép tịnh tiến trên $\mathcal{K}^n$. Khi đó $\mu = \mu_0 + \dots + \mu_n$, trong đó mỗi $\mu_j$ là một hàm định giá liên tục, bất biến qua phép tịnh tiến và thuần nhất bậc $j$.
:::

Ta không chứng minh định lý này ở đây. McMullen đã chứng minh nó [@mcmullen1977], và ta phát biểu nó theo dạng của [@ludwig2023, Theorem 4.2]. Với các hàm định giá bất biến qua phép dời hình, định lý suy ra từ @thm:vltn-hadwiger, với $\mu_j = c_j V_j$. Ở bậc $n$, một định lý của Hadwiger cho $\mu_n = c V_n$ trên các đa diện lồi [@ludwig2023, Theorem 4.3], mà ta không chứng minh, và tính liên tục cho đẳng thức này trên mọi vật thể. Một hàm định giá bậc $0$ là hằng, vì $\mu_0(K) = \mu_0(sK) \to \mu_0(\{0\})$ khi $s \to 0$. Lập luận về bậc ở Bước 3 của chứng minh của @thm:vltn-kinematic là cùng ý tưởng này cho một hàm định giá mà ta đã biết là một đa thức theo $s$.

::: theorem thm:vltn-alesker (Định lý trù mật Alesker) {lean="none: Mathlib không có hàm định giá trên các vật thể lồi"}
Cho $0 \le j \le n$. Các tổ hợp tuyến tính của các hàm định giá $K \mapsto V(K[j], K_1, \dots, K_{n-j})$, với $K_1, \dots, K_{n-j} \in \mathcal{K}^n$, trù mật trong không gian các hàm định giá liên tục, bất biến qua phép tịnh tiến và thuần nhất bậc $j$. Chuẩn là $\|\mu\| = \sup\{|\mu(K)| : K \in \mathcal{K}^n, K \subseteq B\}$.
:::

Ta không chứng minh định lý này ở đây. Alesker đã chứng minh nó [@alesker2001], và ta phát biểu nó theo dạng của [@ludwig2023, Theorem 4.5]. Định lý này xác nhận một giả thuyết của McMullen. Chứng minh dựa trên định lý bất khả quy của Alesker. Theo dạng của [@hofstaetterknoerr2025, Theorem 1.1], định lý bất khả quy nói như sau. Tách các hàm định giá bậc $j$ thành các hàm định giá chẵn, với $\mu(-K) = \mu(K)$, và các hàm định giá lẻ, với $\mu(-K) = -\mu(K)$. Nhóm các ánh xạ tuyến tính khả nghịch tác động theo quy tắc $(g\mu)(K) = \mu(g^{-1}K)$. Khi đó mỗi không gian con bất biến khác không của phần chẵn, hay của phần lẻ, là trù mật. Hofstätter và Knoerr đưa ra một chứng minh mới của định lý này trong một bản thảo tháng 10 năm 2025, được sửa lại vào tháng 11 năm 2025 [@hofstaetterknoerr2025]. Các thể tích hỗn hợp sinh ra một không gian con bất biến như vậy, và đó là cách định lý bất khả quy cho @thm:vltn-alesker [@hofstaetterknoerr2025, Section 1].

Trên mặt cầu, các vật thể lồi trở thành các nón lồi đóng trong $\mathbb{R}^n$, và các phép quay thay cho các phép dời hình. Mỗi nón $C$ như vậy có các thể tích nội tại nón $v_0(C), \dots, v_n(C)$. Một bản thảo tháng 9 năm 2026 của Lotz [@lotz2026, Theorem 1.1] phát biểu định lý Hadwiger trên mặt cầu như sau. Cho $n \ge 2$. Mỗi hàm định giá liên tục $\varphi$ trên các nón lồi đóng, bất biến dưới $SO(n)$, có dạng duy nhất $\varphi(C) = \sum_{i=0}^n \varphi(L_i) v_i(C)$, trong đó $L_i$ là một không gian con tuyến tính $i$ chiều bất kỳ. Lotz nêu tên Knoerr, và độc lập với Knoerr là Wang và Wu, là những người đầu tiên giải quyết giả thuyết này của McMullen. Chứng minh của chính Lotz cắt các nón thành các đơn hình vuông góc (orthoscheme) mang dấu [@lotz2026, Section 1], điều này gợi lại các cách cắt của @sec:vltn-volume.

::: check chk:vltn-beyond

1. Viết $\mu(K) = \operatorname{vol}(K + [0, e_1])$ trên $\mathcal{K}^2$ dưới dạng $\mu_0 + \mu_1 + \mu_2$, với $\mu_j$ thuần nhất bậc $j$.
2. Hàm $K \mapsto V(K, [0, e_1])$ trên $\mathcal{K}^2$ có bất biến qua các phép quay không? Nó là hàm chẵn hay hàm lẻ?
3. Vì sao @thm:vltn-hadwiger không suy ra được từ @thm:vltn-alesker?
:::
