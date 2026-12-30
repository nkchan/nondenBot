import os

from linebot.v3.messaging import ApiClient, Configuration, MessagingApi, PushMessageRequest, TextMessage


def post_line(text):
    configuration = Configuration(access_token=os.environ["CHANNEL_ACCESS_TOKEN"])
    with ApiClient(configuration) as api_client:
        MessagingApi(api_client).push_message(
            PushMessageRequest(
                to=os.environ["GROUPID"],
                messages=[TextMessage(text=text)],
            )
        )


def tokyo_cron(event, context):
    text = "偶数月の第一土曜はみんなでわいわい！！！！！(*´ω｀*)"
    post_line(text)


def year_end(event, context):
    text = "ぼちぼちお正月が近いので福岡で飲み会とかします？？"
    post_line(text)


def obon(event, context):
    text = "ぼちぼちお盆が近いので福岡で飲み会とかします？？"
    post_line(text)
