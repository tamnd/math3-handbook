---
title: "Phân tích thời gian-tần số và nguyên lý bất định"
source: content/C6-signal-processing/06-time-frequency/index.md
source_hash: "4eb470e0"
translator: agent
reviewed_by: ""
---

Một tiếng huýt sáo bắt đầu ở $500$ Hz và lên đến $1500$ Hz trong một giây. Phát ngược lại, nó đi xuống từ $1500$ Hz đến $500$ Hz. Không ai nhầm hai âm thanh này với nhau, nhưng các biến đổi Fourier của chúng có cùng môđun tại mọi tần số (@fig:tfrq-whistles). Làm sao ta ghi lại một âm thanh để thấy được nốt nào đến khi nào?

::: figure fig:tfrq-whistles {fig=c6-tfrq-whistles width=0.95}
Một tiếng huýt sáo đi lên (trên) và cùng tiếng huýt sáo đó phát ngược (dưới). Bên trái: $20$ mili giây đầu tiên của hai âm thanh. Ở giữa: môđun của hai biến đổi bằng nhau. Bên phải: tần số mạnh nhất của mỗi đoạn ngắn cho thấy chiều đi.
:::

Một bản nhạc trả lời bằng một trang giấy có thời gian trên một trục và tần số trên trục kia. Chương này dựng những trang như vậy cho các tín hiệu. Một cửa sổ trượt cắt tín hiệu thành các đoạn, và mỗi đoạn có biến đổi riêng. Các đoạn chứa toàn bộ tín hiệu, và ta có thể dựng lại nó từ chúng. Bất đẳng thức Heisenberg định ra cái giá phải trả: một trang rõ nét theo thời gian thì nhòe theo tần số.

Các đoạn chồng lên nhau, nên chúng chứa nhiều số hơn tín hiệu. Ta nghiên cứu các hệ vectơ như vậy, gọi là khung, và hỏi liệu một hệ không có dư thừa có làm được cùng việc đó không. Định lý của Balian và Low trả lời là không với các hàm mũ. Với các côsin, câu trả lời là có, và các bộ mã hóa âm thanh dùng điều này.

## Mục tiêu

Sau chương này, bạn có thể:

- tính một phổ đồ và chọn độ dài cửa sổ của nó;
- dựng lại một tín hiệu từ biến đổi Fourier thời gian ngắn của nó, và tìm một tín hiệu có các môđun cho trước;
- tìm các cận và khung đối ngẫu của một khung, và tính toán với chúng bằng phép lặp;
- quyết định khi nào các bản sao đã dời và điều biến của một cửa sổ tạo thành một khung;
- chứng minh rằng không cơ sở trực chuẩn nào thuộc loại này được định vị tốt cả theo thời gian lẫn theo tần số;
- dựng một cơ sở trực chuẩn gồm các côsin nhân với cửa sổ và chồng lên nhau;
- đọc tần số tại một thời điểm từ tín hiệu giải tích và từ phân bố Wigner.

## Kiến thức cần có

Từ N8 bạn cần biến đổi Fourier thời gian ngắn (@def:uncp-stft), các độ phân tán $\Delta(f)$ và $\Delta(\hat f)$ (@def:uncp-spread), và bất đẳng thức Heisenberg (@thm:uncp-heisenberg). Bạn cũng cần định lý Plancherel (@thm:plch-plancherel) và biến đổi Hilbert (@def:plch-hilbert). Từ N7 bạn cần các hệ trực chuẩn đầy đủ (@thm:hilb-parseval), định lý Riesz-Fréchet (@thm:hilb-riesz-frechet) và toán tử liên hợp (@def:sptr-hilbert-adjoint). Từ N6 bạn cần định lý Fubini (@thm:fub-fubini). Tín hiệu và bản ghi được hiểu như trong Chương 1 (@def:ltis-signal). Chương 3 cho biến đổi rời rạc, cách tính nhanh biến đổi này và cửa sổ Hann (@def:fftp-window).

Như trong N8, $\hat f(\xi) = \int f(t) e^{-2\pi i t \xi} \, dt$, $\langle f, g \rangle = \int \overline{f} g$, và $\lVert \cdot \rVert$ là chuẩn của $L^2$ hoặc $\ell^2$. Với $f \in L^2(\mathbb{R})$, $\hat f$ là biến đổi Fourier-Plancherel của nó. Biến $t$ là một thời điểm tính bằng giây và $\xi$ là một tần số tính bằng héc.
