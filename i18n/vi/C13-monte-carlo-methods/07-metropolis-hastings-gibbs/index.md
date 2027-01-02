---
title: "Metropolis-Hastings và lấy mẫu Gibbs"
source: content/C13-monte-carlo-methods/07-metropolis-hastings-gibbs/index.md
source_hash: "ec50fa18"
translator: agent
reviewed_by: ""
---

Chương 6 xuất phát từ một hạch và đi tìm phân phối bất biến của nó. Ở đây phân phối $\pi$ đã cho trước, thường dưới dạng một mật độ chỉ biết sai khác một hằng số, và ta dựng các hạch giữ nó bất biến. Hạch Metropolis-Hastings đề xuất một bước đi và chấp nhận nó với một xác suất chỉ dùng các tỉ số của $\pi$. Bộ lấy mẫu Gibbs cập nhật mỗi lần một khối tọa độ, từ phân phối có điều kiện của khối đó. Cả hai đều khả nghịch, và điều này chứng minh tính bất biến trong vài dòng. Các câu hỏi khó hơn là xích có đến được mọi tập hay không, và trong hai xích đúng thì xích nào tốt hơn. Thứ tự Peskun trả lời câu hỏi thứ hai cho các xích khả nghịch, và một phép tính trong số chiều cao cho tỉ lệ chấp nhận $0.234$.

::: figure fig:mhgs-opening {fig=c13-mhgs-opening width=0.95 panels=3}
Metropolis bước ngẫu nhiên trên mật độ hình quả chuối $\propto \exp(-x^2/2 - (y - x^2)^2/2)$, xuất phát từ $(0, 0)$, qua $1000$ bước với các cỡ bước $h = 0.1$, $2$ và $30$. Các đường cong kín chứa $50$, $90$ và $99$ phần trăm khối lượng. (a) Bước ngắn: gần như mọi bước đều được chấp nhận, và quỹ đạo bò chậm. (b) Bước cỡ vừa phải: quỹ đạo phủ kín quả chuối. (c) Bước dài: không đề xuất nào được chấp nhận trong $1000$ bước này, và xích đứng yên tại $(0, 0)$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- viết hạch Metropolis-Hastings cho một đề xuất có mật độ, và chứng minh rằng nó khả nghịch;
- chứng minh rằng Metropolis bước ngẫu nhiên là tối giản và không tuần hoàn, và rằng các tập compact của nó là tập nhỏ;
- suy ra xác suất chấp nhận của bộ lấy mẫu độc lập, và nhận biết khi nào xích bị kẹt;
- dựng các bộ lấy mẫu Gibbs quét tuần tự và quét ngẫu nhiên, và chứng minh rằng chúng giữ phân phối mục tiêu bất biến;
- xem bổ sung dữ liệu và lấy mẫu lát cắt như các bộ lấy mẫu Gibbs hai khối, và chứng minh rằng xích biên có một toán tử dương;
- so sánh hai xích khả nghịch trên một không gian hữu hạn bằng thứ tự Peskun, và chứng minh rằng quy tắc Metropolis là quy tắc chấp nhận tốt nhất;
- tính tỉ lệ chấp nhận của Metropolis bước ngẫu nhiên trên một phân phối chuẩn trong số chiều cao, và giải thích tỉ lệ $0.234$.

## Kiến thức cần có

Từ Chương 6, bạn cần các [[markov-kernel|hạch Markov]] trên một không gian tổng quát và các [[invariant-measure-kernel|độ đo bất biến]] của chúng (@sec:gssc-kernels), các hạch khả nghịch (@def:gssc-reversible-kernel, @prop:gssc-reversible-invariant), [[phi-irreducible-kernel|tính φ-tối giản]] và [[small-set|tập nhỏ]] (@def:gssc-phi-irreducible, @def:gssc-small-set), và tính không tuần hoàn (@def:gssc-aperiodic). Từ P4, bạn cần [[markov-chain-clt|định lý giới hạn trung tâm cho xích Markov]] (@thm:renw-chain-clt) và độ đo chuyến đi (@eq:cmc-excursion-measure, @eq:cmc-kac), mà Mục 7.7 dùng trên một không gian hữu hạn. Từ P1, bạn cần [[detailed-balance|cân bằng chi tiết]] (@def:reversible-chain) và [[conditional-density|mật độ có điều kiện]] của một cặp biến. Lý thuyết độ đo chỉ đi vào qua định lý Tonelli. Mục 7.8 dùng hàm phân phối chuẩn $\Phi$ và phân phối khi bình phương.
