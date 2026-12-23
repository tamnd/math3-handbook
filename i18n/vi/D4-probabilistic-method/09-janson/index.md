---
title: "Bất đẳng thức Janson và số clique của G(n, 1/2)"
source: content/D4-probabilistic-method/09-janson/index.md
source_hash: "9ced0059"
translator: agent
reviewed_by: ""
---

Trung bình, đồ thị $G(100, 0.03)$ chứa $\binom{100}{3} \cdot 0.03^3 \approx 4.37$ tam giác. Xác suất để nó không chứa tam giác nào là bao nhiêu? Nếu $161700$ bộ ba đỉnh độc lập với nhau thì câu trả lời sẽ là $e^{-4.37} \approx 0.0127$. Một chương trình tìm được khoảng $0.0190$. Các bộ ba không độc lập: hai tam giác có chung một cạnh dễ cùng xuất hiện hơn, và điều này cũng làm cho biến cố “không có tam giác” dễ xảy ra hơn.

::: figure fig:jsn-opening {fig=d4-jsn-opening width=1}
Xác suất để $G(100, p)$ không có tam giác, theo $pn$, với $p = 0.003, 0.006, \dots, 0.03$. Mỗi chấm là tỉ lệ các mẫu không có tam giác trong $20000$ mẫu (hạt giống 2026). Đường cong là $e^{-\mu}$ với $\mu = \binom{100}{3} p^3$. Tại $pn = 1.5$, chấm ở mức $0.5894$ và đường cong ở mức $0.5794$; tại $pn = 3$, chúng ở mức $0.0190$ và $0.0127$.
:::

Chương 8 đã cho một cận dưới của xác suất như vậy: các biến cố “bộ ba sinh ra một tam giác” là biến cố tăng, nên theo bất đẳng thức Harris, biến cố “không có tam giác” có xác suất ít nhất bằng xác suất trong trường hợp các biến cố độc lập. Chương này chứng minh một cận trên có cùng dạng. S. Janson tìm ra nó năm 1990 [@janson1990]. Khi các cặp phụ thuộc có trọng số nhỏ, xác suất để không biến cố nào xảy ra gần với $e^{-\mu}$, trong đó $\mu$ là số trung bình các biến cố xảy ra.

Chương này chứng minh bất đẳng thức Janson và dạng mở rộng của nó, và tìm các giới hạn Poisson của các số đếm bằng sàng Brun. Sau đó chương quay sang $G(n, 1/2)$. Số clique nhỏ hơn $k_0 - 3$ với xác suất không quá $e^{-n^{2 - o(1)}}$. Cận này cho ta sắc số của $G(n, 1/2)$, một định lý của B. Bollobás. Các mục cuối xét các tập số nguyên ngẫu nhiên không chứa cấp số cộng độ dài $3$, và đuôi trên.

## Mục tiêu

Sau chương này, bạn có thể:

- tính các tổng $\mu$ và $\Delta$ cho một họ biến cố $\{B_i \subseteq R\}$, và chặn cả hai phía xác suất để không biến cố nào xảy ra;
- chứng minh bất đẳng thức Janson theo lập luận của Boppana và Spencer, và chứng minh dạng mở rộng của nó bằng một họ con ngẫu nhiên;
- chứng minh một giới hạn Poisson bằng sàng Brun, như với các bản sao của một đồ thị cân bằng ngặt tại ngưỡng của nó;
- chứng minh rằng biến cố $\omega(G(n, 1/2)) < k_0 - 3$ có xác suất không quá $e^{-n^{2 - o(1)}}$;
- chứng minh rằng whp $\chi(G(n, 1/2)) = (1 + o(1)) \, n / (2 \log_2 n)$;
- ước lượng các xác suất này bằng một chương trình, và so sánh chúng với các cận.

## Kiến thức cần có

Từ P1, bạn cần [[poisson-distribution|phân phối Poisson]] (@def:poisson), [[total-variation-distance|khoảng cách biến phân toàn phần]] (@def:total-variation) và cận hợp (@thm:union-bound). Từ D1, bạn cần [[clique|clique]] và [[independent-set|tập độc lập]] (@def:col-clique-independent), [[chromatic-number|sắc số]] (@def:chromatic-number), [[inclusion-exclusion|nguyên lý bao hàm và loại trừ]] (@thm:inclusion-exclusion) và các bất đẳng thức Bonferroni (@thm:bonferroni). Từ Chương 3, bạn cần tổng $\Delta$ trên các cặp phụ thuộc (@def:smm-delta, @prop:smm-variance-indicators) và số clique của $G(n, 1/2)$ (@thm:smm-clique-two-point). Từ Chương 4, bạn cần [[binomial-random-graph|đồ thị ngẫu nhiên]] $G(n, p)$ (@def:gnp-model), [[strictly-balanced-graph|đồ thị cân bằng ngặt]] (@def:gnp-balanced) và mômen giai thừa (@prop:gnp-factorial-moments). Từ Chương 8, bạn cần [[up-set|tập trên]] (@def:corr-up-set) và [[harris-inequality|bất đẳng thức Harris]] (@thm:corr-harris, @cor:corr-harris-product).
