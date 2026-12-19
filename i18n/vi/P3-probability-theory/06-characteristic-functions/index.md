---
title: Hàm đặc trưng và định lý liên tục Lévy
source: content/P3-probability-theory/06-characteristic-functions/index.md
source_hash: "49b3ebcc"
translator: agent
reviewed_by: ""
---

Rút $10\,000$ giá trị của phân phối Cauchy chuẩn tắc, với mật độ $1/(\pi(1 + x^2))$. @ex:slaw-cauchy-means đã chỉ ra rằng các trung bình chạy của chúng không ổn định. Với hạt giống $1$, chương trình Go của chương này cho các trung bình $-0.4853$, $1.5999$ và $1.0232$ sau $100$, $1000$ và $10\,000$ giá trị. Hàm sinh mômen cũng không giúp được gì: $\mathbb{E}[e^{tX}] = \infty$ với mỗi $t \ne 0$. Bây giờ hãy thay hàm mũ thực $e^{tx}$ bằng hàm mũ phức $e^{itx} = \cos tx + i \sin tx$, có môđun $1$. Trung bình của nó trên mẫu là một số phức với mỗi $t$, và số này gần với $e^{-\lvert t \rvert}$. Tại $t = 1$, chương trình cho $0.3568 - 0.0027i$, so với $e^{-1} = 0.3679$. @fig:chf-opening vẽ toàn bộ đường cong.

::: figure fig:chf-opening {fig=p3-chf-opening width=1.0 panels=2}
Trung bình của $e^{itx}$ trên $10\,000$ giá trị Cauchy chuẩn tắc, tại $81$ điểm $t$ của $[-5, 5]$. (a) Phần thực (các chấm), so với $e^{-\lvert t \rvert}$. (b) Phần ảo (các chấm), có giá trị chính xác là $0$, cùng một dải có độ rộng $1/\sqrt{10\,000} = 0.01$ ở mỗi phía (tô bóng). Các giá trị đến từ bộ sinh của numpy với hạt giống $1$.
:::

Hàm $\varphi_X(t) = \mathbb{E}[e^{itX}]$ là hàm đặc trưng của $X$. Nó tồn tại với mỗi phân phối và mỗi $t$ thực, nó xác định phân phối, và nó biến tổng của các biến độc lập thành tích. Ba sự kiện này làm cho nó trở thành công cụ chính cho các luật giới hạn của xác suất. Chương này chứng minh chúng. Công thức nghịch đảo khôi phục phân phối từ $\varphi_X$. Các đạo hàm của $\varphi_X$ tại $0$ cho các mômen, cùng với một cận Taylor cho $e^{ix}$ để kiểm soát sai số. Định lý liên tục Lévy nói rằng các phân phối hội tụ yếu khi và chỉ khi các hàm đặc trưng của chúng hội tụ, miễn là giới hạn liên tục tại $0$. Với các công cụ này, ta chứng minh các định lý mà P1 đã dùng mà không chứng minh: các định lý duy nhất và định lý liên tục cho hàm sinh mômen, và định lý giới hạn trung tâm cho mỗi phân phối có phương sai hữu hạn. Mục cuối mở rộng lý thuyết cho các vectơ ngẫu nhiên bằng phương pháp của Cramér và Wold, và chỉ ra những hàm nào là hàm đặc trưng.

Các ví dụ Go tính các hàm đặc trưng thực nghiệm của các mẫu có hạt giống và nghịch đảo các hàm đặc trưng để được các mật độ. Chúng nêu một hạt giống $s$ cho bộ sinh `rand.New(rand.NewPCG(s, 2026))` của Go. Các chương trình vẽ hình dùng bộ sinh của numpy, nên các mẫu của chúng khác với các mẫu của các ví dụ Go.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán với các biến ngẫu nhiên phức và kỳ vọng của chúng, và dùng $\lvert \mathbb{E}[Z] \rvert \le \mathbb{E}\lvert Z \rvert$;
- tìm hàm đặc trưng của các phân phối thường gặp, và của tổng các biến độc lập;
- khôi phục một phân phối, một mật độ hay một nguyên tử từ hàm đặc trưng của nó bằng công thức nghịch đảo;
- nhận các mômen từ các đạo hàm của một hàm đặc trưng, và chặn sai số của khai triển Taylor của nó;
- chứng minh định lý liên tục Lévy, và dùng cận đuôi để chỉ ra rằng một họ phân phối là chặt;
- chứng minh các định lý duy nhất và định lý liên tục cho hàm sinh mômen, và định lý giới hạn trung tâm;
- dùng phương pháp Cramér-Wold cho các vectơ ngẫu nhiên, và áp dụng tiêu chuẩn Pólya để chỉ ra rằng một hàm là hàm đặc trưng.

## Kiến thức cần có

Từ P1, bạn cần hàm sinh mômen (Chương 9) và định lý giới hạn trung tâm cùng phép chứng minh nó bằng hàm sinh mômen (Chương 11). Từ N1, bạn cần định lý Taylor (Chương 9). Từ N6, bạn cần các định lý hội tụ và các tích phân phụ thuộc tham số (Chương 6), cùng định lý Fubini (Chương 7). Từ Chương 2, 3 và 5, bạn cần kỳ vọng, tính độc lập, tính chặt và định lý Prokhorov.
